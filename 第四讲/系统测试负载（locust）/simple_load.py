"""
简单并发负载脚本（替代 Locust）。
使用线程模拟 N 个用户，每个用户循环执行：
  - POST /order JSON {"item":"book","qty":1}
  - 随机等待 1-3 秒（模拟 `between(1,3)`）
运行结束后写入 `simple_load_results.csv`，并打印摘要。

用法:
  python simple_load.py --host http://localhost:8000 -u 100 -t 60

注意：需要已安装 `requests`。
"""

import argparse
import csv
import random
import threading
import time
from datetime import datetime

import requests


def worker_thread(thread_id, host, stop_event, results):
    url = host.rstrip('/') + '/order'
    while not stop_event.is_set():
        start = time.monotonic()
        success = False
        status = None
        try:
            r = requests.post(url, json={"item": "book", "qty": 1}, timeout=10)
            elapsed = (time.monotonic() - start) * 1000.0
            status = r.status_code
            success = r.ok
        except Exception as e:
            elapsed = (time.monotonic() - start) * 1000.0
            status = None
            success = False
        ts = datetime.utcnow().isoformat() + 'Z'
        results.append((ts, thread_id, elapsed, status if status is not None else '', success))
        # wait between 1 and 3 seconds
        wait = random.uniform(1, 3)
        # but exit quickly if stop_event set
        end_wait = time.monotonic() + wait
        while time.monotonic() < end_wait:
            if stop_event.is_set():
                break
            time.sleep(0.05)


def run_load(host, users, run_time, out_csv):
    threads = []
    stop_event = threading.Event()
    results = []  # simple list, append is thread-safe for CPython

    for i in range(users):
        t = threading.Thread(target=worker_thread, args=(i, host, stop_event, results), daemon=True)
        threads.append(t)
        t.start()

    print(f"Started {users} threads, running for {run_time} seconds against {host}")
    start = time.monotonic()
    try:
        while time.monotonic() - start < run_time:
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("Interrupted by user, stopping...")
    stop_event.set()

    # wait threads to finish
    for t in threads:
        t.join(timeout=1)

    # write CSV
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp','thread_id','elapsed_ms','status_code','success'])
        for row in results:
            writer.writerow(row)

    # summary
    total = len(results)
    if total == 0:
        print('No requests were recorded.')
        return
    successes = sum(1 for r in results if r[4])
    failures = total - successes
    latencies = [r[2] for r in results]
    avg = sum(latencies)/len(latencies)
    p50 = sorted(latencies)[int(len(latencies)*0.50)]
    p95 = sorted(latencies)[min(int(len(latencies)*0.95), len(latencies)-1)]
    p99 = sorted(latencies)[min(int(len(latencies)*0.99), len(latencies)-1)]

    print('\nRun complete')
    print(f'Total requests: {total}')
    print(f'Successes: {successes}, Failures: {failures}')
    print(f'Avg latency: {avg:.1f} ms, p50: {p50:.1f} ms, p95: {p95:.1f} ms, p99: {p99:.1f} ms')
    print(f'CSV saved to: {out_csv}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--host', '-H', default='http://localhost:8000', help='目标主机（含协议）')
    parser.add_argument('-u', '--users', type=int, default=100, help='并发用户数')
    parser.add_argument('-t', '--run-time', type=int, default=60, help='运行时长（秒）')
    parser.add_argument('--out', default='simple_load_results.csv', help='输出 CSV 文件名')
    args = parser.parse_args()

    run_load(args.host, args.users, args.run_time, args.out)
