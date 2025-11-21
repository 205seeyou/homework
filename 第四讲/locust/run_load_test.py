"""
简单负载测试脚本 - 模拟 Locust 行为
模拟 100 个用户并发请求 /order 接口，观察响应时间
"""
import time
import threading
import random
import requests
from collections import defaultdict
from datetime import datetime

# 配置
HOST = "http://127.0.0.1:5000"
USERS = 100
RUN_TIME = 60  # 秒
MIN_WAIT = 1
MAX_WAIT = 3

# 统计数据
stats = {
    'total_requests': 0,
    'success': 0,
    'failed': 0,
    'response_times': [],
    'lock': threading.Lock()
}

def user_task(user_id, stop_event):
    """模拟单个用户行为"""
    while not stop_event.is_set():
        start_time = time.time()
        try:
            response = requests.post(
                f"{HOST}/order",
                json={"item": "book", "qty": 1},
                timeout=10
            )
            response_time = (time.time() - start_time) * 1000  # 转换为毫秒
            
            with stats['lock']:
                stats['total_requests'] += 1
                if response.status_code == 200:
                    stats['success'] += 1
                else:
                    stats['failed'] += 1
                stats['response_times'].append(response_time)
                
        except Exception as e:
            with stats['lock']:
                stats['total_requests'] += 1
                stats['failed'] += 1
        
        # 等待 1-3 秒（模拟用户思考时间）
        wait_time = random.uniform(MIN_WAIT, MAX_WAIT)
        if stop_event.wait(wait_time):
            break

def print_stats():
    """打印统计信息"""
    with stats['lock']:
        total = stats['total_requests']
        success = stats['success']
        failed = stats['failed']
        times = stats['response_times'].copy()
    
    if not times:
        print("没有收集到数据")
        return
    
    times.sort()
    avg_time = sum(times) / len(times)
    min_time = times[0]
    max_time = times[-1]
    p50 = times[int(len(times) * 0.50)]
    p95 = times[int(len(times) * 0.95)] if len(times) > 1 else times[0]
    p99 = times[int(len(times) * 0.99)] if len(times) > 1 else times[0]
    
    print("\n" + "="*60)
    print(f"总请求数: {total}")
    print(f"成功: {success} ({success/total*100:.1f}%)")
    print(f"失败: {failed} ({failed/total*100:.1f}%)")
    print(f"\n响应时间统计 (ms):")
    print(f"  最小: {min_time:.2f}")
    print(f"  最大: {max_time:.2f}")
    print(f"  平均: {avg_time:.2f}")
    print(f"  P50:  {p50:.2f}")
    print(f"  P95:  {p95:.2f}")
    print(f"  P99:  {p99:.2f}")
    print("="*60)

def main():
    print(f"开始负载测试:")
    print(f"  目标主机: {HOST}")
    print(f"  并发用户数: {USERS}")
    print(f"  运行时间: {RUN_TIME} 秒")
    print(f"  用户等待时间: {MIN_WAIT}-{MAX_WAIT} 秒")
    print("\n测试进行中", end="", flush=True)
    
    # 创建停止事件
    stop_event = threading.Event()
    
    # 启动所有用户线程
    threads = []
    for i in range(USERS):
        t = threading.Thread(target=user_task, args=(i, stop_event), daemon=True)
        t.start()
        threads.append(t)
    
    # 运行指定时间
    start_time = time.time()
    try:
        while time.time() - start_time < RUN_TIME:
            time.sleep(1)
            print(".", end="", flush=True)
            # 每 10 秒打印一次进度
            elapsed = int(time.time() - start_time)
            if elapsed % 10 == 0 and elapsed > 0:
                with stats['lock']:
                    rps = stats['total_requests'] / elapsed
                print(f" [{elapsed}s, RPS: {rps:.1f}]", end="", flush=True)
    except KeyboardInterrupt:
        print("\n\n用户中断测试")
    
    # 停止所有线程
    print("\n\n正在停止所有用户...")
    stop_event.set()
    
    # 等待线程结束
    for t in threads:
        t.join(timeout=2)
    
    # 打印最终统计
    print_stats()
    
    # 计算 RPS
    total_time = time.time() - start_time
    with stats['lock']:
        rps = stats['total_requests'] / total_time
    print(f"\n平均 RPS (每秒请求数): {rps:.2f}")

if __name__ == "__main__":
    main()
