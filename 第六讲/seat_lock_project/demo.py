# demo.py
"""
座位锁定系统演示脚本
展示系统的基本功能和使用方法
"""

import time
from app.seat_lock import seat_lock_system

def print_separator():
    """打印分隔线"""
    print("\n" + "=" * 60)

def demo_basic_operations():
    """演示基本操作"""
    print("=== 基本操作演示 ===")
    
    # 锁定座位
    print("\n1. 锁定座位A1给用户user1")
    result = seat_lock_system.lock("A1", "user1")
    print(f"   锁定结果: {'成功' if result else '失败'}")
    
    # 检查状态
    print("\n2. 检查座位A1状态")
    is_locked = seat_lock_system.is_locked("A1")
    print(f"   座位A1是否被锁定: {'是' if is_locked else '否'}")
    
    # 获取锁定信息
    print("\n3. 获取座位A1锁定信息")
    lock_info = seat_lock_system.get_lock_info("A1")
    if lock_info:
        print(f"   用户: {lock_info['user']}")
        print(f"   剩余时间: {lock_info['remaining_time']:.1f}秒")
    else:
        print("   座位未被锁定")
    
    # 尝试锁定已被锁定的座位
    print("\n4. 用户user2尝试锁定座位A1")
    result = seat_lock_system.lock("A1", "user2")
    print(f"   锁定结果: {'成功' if result else '失败'}")
    
    # 解锁座位
    print("\n5. 用户user1解锁座位A1")
    result = seat_lock_system.unlock("A1", "user1")
    print(f"   解锁结果: {'成功' if result else '失败'}")
    
    # 验证解锁结果
    print("\n6. 验证座位A1状态")
    is_locked = seat_lock_system.is_locked("A1")
    print(f"   座位A1是否被锁定: {'是' if is_locked else '否'}")

def demo_expire_mechanism():
    """演示过期机制"""
    print("\n=== 过期机制演示 ===")
    
    # 创建一个短超时的系统
    from app.seat_lock import SeatLockSystem
    short_lock = SeatLockSystem(timeout=5)  # 5秒超时
    
    print("\n1. 锁定座位B1给用户user3（5秒超时）")
    result = short_lock.lock("B1", "user3")
    print(f"   锁定结果: {'成功' if result else '失败'}")
    
    # 等待过期
    print("\n2. 等待6秒让锁定过期...")
    for i in range(6):
        time.sleep(1)
        print(f"   {i+1}秒...")
    
    # 检查状态
    print("\n3. 检查座位B1状态")
    is_locked = short_lock.is_locked("B1")
    print(f"   座位B1是否被锁定: {'是' if is_locked else '否'}")
    
    # 重新锁定
    print("\n4. 用户user4重新锁定座位B1")
    result = short_lock.lock("B1", "user4")
    print(f"   锁定结果: {'成功' if result else '失败'}")

def demo_extend_function():
    """演示延长锁定功能"""
    print("\n=== 延长锁定功能演示 ===")
    
    # 锁定座位
    print("\n1. 锁定座位C1给用户user5")
    result = seat_lock_system.lock("C1", "user5")
    print(f"   锁定结果: {'成功' if result else '失败'}")
    
    # 获取初始信息
    lock_info = seat_lock_system.get_lock_info("C1")
    print(f"   初始剩余时间: {lock_info['remaining_time']:.1f}秒")
    
    # 延长锁定
    print("\n2. 延长锁定时间30秒")
    result = seat_lock_system.extend_lock("C1", "user5", 30)
    print(f"   延长结果: {'成功' if result else '失败'}")
    
    # 验证延长结果
    lock_info = seat_lock_system.get_lock_info("C1")
    print(f"   延长后剩余时间: {lock_info['remaining_time']:.1f}秒")
    
    # 错误用户尝试延长
    print("\n3. 用户user6尝试延长锁定")
    result = seat_lock_system.extend_lock("C1", "user6", 10)
    print(f"   延长结果: {'成功' if result else '失败'}")

def demo_batch_operations():
    """演示批量操作"""
    print("\n=== 批量操作演示 ===")
    
    # 锁定多个座位
    print("\n1. 锁定多个座位")
    seats = [("D1", "user7"), ("D2", "user8"), ("D3", "user9")]
    for seat_id, user in seats:
        result = seat_lock_system.lock(seat_id, user)
        print(f"   锁定{seat_id}给{user}: {'成功' if result else '失败'}")
    
    # 获取所有锁定座位
    print("\n2. 获取所有锁定座位信息")
    all_locked = seat_lock_system.get_all_locked_seats()
    for seat_id, info in all_locked.items():
        print(f"   {seat_id}: 用户{info['user']}, 剩余{info['remaining_time']:.1f}秒")
    
    # 清除所有锁定
    print("\n3. 清除所有锁定")
    cleared_count = seat_lock_system.clear_all_locks()
    print(f"   已清除{cleared_count}个锁定")
    
    # 验证清除结果
    print("\n4. 验证清除结果")
    all_locked = seat_lock_system.get_all_locked_seats()
    print(f"   剩余锁定座位数量: {len(all_locked)}")

def main():
    """主演示函数"""
    print("座位锁定系统演示")
    print("=" * 60)
    
    try:
        # 演示各个功能模块
        demo_basic_operations()
        print_separator()
        
        demo_expire_mechanism()
        print_separator()
        
        demo_extend_function()
        print_separator()
        
        demo_batch_operations()
        print_separator()
        
        print("演示完成！")
        
    except Exception as e:
        print(f"演示过程中出现错误: {e}")
    finally:
        # 清理所有锁定
        seat_lock_system.clear_all_locks()

if __name__ == "__main__":
    main()