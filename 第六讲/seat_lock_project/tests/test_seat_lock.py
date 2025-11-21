# tests/test_seat_lock.py
"""
座位锁定系统测试脚本
测试座位锁定系统的各种功能和边界情况
"""

import time
import pytest
from app.seat_lock import SeatLockSystem, seat_lock_system

class TestSeatLockSystem:
    """座位锁定系统测试类"""
    
    def setup_method(self):
        """每个测试方法执行前的设置"""
        self.seat_lock = SeatLockSystem(timeout=10)  # 使用10秒超时便于测试
    
    def teardown_method(self):
        """每个测试方法执行后的清理"""
        self.seat_lock.clear_all_locks()
    
    def test_lock_and_expire(self):
        """测试座位锁定和过期功能"""
        # 锁定座位A1
        assert self.seat_lock.lock("A1", "user1") == True
        
        # 检查座位是否被锁定
        assert self.seat_lock.is_locked("A1") == True
        
        # 获取锁定信息
        lock_info = self.seat_lock.get_lock_info("A1")
        assert lock_info is not None
        assert lock_info['user'] == "user1"
        assert lock_info['remaining_time'] > 0
        
        # 手动设置过期时间为过去
        if "A1" in self.seat_lock.locked_seats:
            self.seat_lock.locked_seats["A1"]["expire"] = time.time() - 1
        
        # 检查座位是否过期
        assert self.seat_lock.is_locked("A1") == False
        
        # 过期后锁定信息应为None
        assert self.seat_lock.get_lock_info("A1") is None
    
    def test_relock_after_expire(self):
        """测试座位过期后重新锁定功能"""
        # 第一次锁定座位A1
        assert self.seat_lock.lock("A1", "user1") == True
        assert self.seat_lock.is_locked("A1") == True
        
        # 手动设置过期
        if "A1" in self.seat_lock.locked_seats:
            self.seat_lock.locked_seats["A1"]["expire"] = time.time() - 1
        
        # 过期后检查
        assert self.seat_lock.is_locked("A1") == False
        
        # 重新锁定给另一个用户
        assert self.seat_lock.lock("A1", "user2") == True
        assert self.seat_lock.is_locked("A1") == True
        
        # 验证新用户锁定信息
        lock_info = self.seat_lock.get_lock_info("A1")
        assert lock_info is not None
        assert lock_info['user'] == "user2"
    
    def test_lock_occupied_seat(self):
        """测试锁定已被占用的座位"""
        # 用户1锁定座位A1
        assert self.seat_lock.lock("A1", "user1") == True
        
        # 用户2尝试锁定同一个座位，应失败
        assert self.seat_lock.lock("A1", "user2") == False
        
        # 座位仍属于用户1
        lock_info = self.seat_lock.get_lock_info("A1")
        assert lock_info['user'] == "user1"
    
    def test_unlock_seat(self):
        """测试解锁座位功能"""
        # 锁定座位
        assert self.seat_lock.lock("A1", "user1") == True
        
        # 正确用户解锁
        assert self.seat_lock.unlock("A1", "user1") == True
        assert self.seat_lock.is_locked("A1") == False
        
        # 重新锁定
        assert self.seat_lock.lock("A1", "user1") == True
        
        # 错误用户解锁，应失败
        assert self.seat_lock.unlock("A1", "user2") == False
        assert self.seat_lock.is_locked("A1") == True
    
    def test_extend_lock_time(self):
        """测试延长锁定时间功能"""
        # 锁定座位
        assert self.seat_lock.lock("A1", "user1") == True
        
        # 获取初始剩余时间
        initial_info = self.seat_lock.get_lock_info("A1")
        initial_remaining = initial_info['remaining_time']
        
        # 延长锁定时间
        assert self.seat_lock.extend_lock("A1", "user1", 5) == True
        
        # 验证时间延长
        extended_info = self.seat_lock.get_lock_info("A1")
        assert extended_info['remaining_time'] > initial_remaining
        assert extended_info['remaining_time'] <= initial_remaining + 5 + 1  # 允许1秒误差
        
        # 错误用户延长锁定，应失败
        assert self.seat_lock.extend_lock("A1", "user2", 5) == False
    
    def test_get_all_locked_seats(self):
        """测试获取所有锁定座位信息"""
        # 锁定多个座位
        assert self.seat_lock.lock("A1", "user1") == True
        assert self.seat_lock.lock("A2", "user2") == True
        assert self.seat_lock.lock("B1", "user1") == True
        
        # 获取所有锁定座位
        all_locked = self.seat_lock.get_all_locked_seats()
        
        # 验证数量和信息
        assert len(all_locked) == 3
        assert "A1" in all_locked
        assert "A2" in all_locked
        assert "B1" in all_locked
        assert all_locked["A1"]["user"] == "user1"
        assert all_locked["A2"]["user"] == "user2"
    
    def test_clear_all_locks(self):
        """测试清除所有锁定功能"""
        # 锁定多个座位
        assert self.seat_lock.lock("A1", "user1") == True
        assert self.seat_lock.lock("A2", "user2") == True
        
        # 清除所有锁定
        cleared_count = self.seat_lock.clear_all_locks()
        assert cleared_count == 2
        
        # 验证所有座位都已解锁
        assert self.seat_lock.is_locked("A1") == False
        assert self.seat_lock.is_locked("A2") == False
        assert len(self.seat_lock.get_all_locked_seats()) == 0
    
    def test_invalid_parameters(self):
        """测试无效参数处理"""
        # 空座位ID
        with pytest.raises(ValueError):
            self.seat_lock.lock("", "user1")
        
        # 空用户标识
        with pytest.raises(ValueError):
            self.seat_lock.lock("A1", "")
        
        # 无效延长时间
        self.seat_lock.lock("A1", "user1")
        with pytest.raises(ValueError):
            self.seat_lock.extend_lock("A1", "user1", -10)
    
    def test_concurrent_locking(self):
        """测试并发锁定场景"""
        # 模拟多个用户同时尝试锁定同一个座位
        results = []
        for i in range(5):
            user = f"user{i+1}"
            result = self.seat_lock.lock("A1", user)
            results.append((user, result))
        
        # 只有一个用户能成功锁定
        successful = [r for r in results if r[1]]
        assert len(successful) == 1
        
        # 验证成功锁定的用户
        successful_user = successful[0][0]
        lock_info = self.seat_lock.get_lock_info("A1")
        assert lock_info['user'] == successful_user
    
    def test_timeout_mechanism(self):
        """测试超时机制"""
        # 创建一个短超时的锁定系统
        short_lock = SeatLockSystem(timeout=2)
        
        # 锁定座位
        assert short_lock.lock("A1", "user1") == True
        assert short_lock.is_locked("A1") == True
        
        # 等待超时
        time.sleep(3)
        
        # 座位应该已过期
        assert short_lock.is_locked("A1") == False

class TestSingletonSeatLock:
    """测试单例模式的座位锁定系统"""
    
    def test_singleton_instance(self):
        """测试单例实例是否唯一"""
        # 导入另一个实例
        from app.seat_lock import seat_lock_system as instance2
        
        # 验证两个实例是同一个对象
        assert seat_lock_system is instance2
        
        # 在一个实例中锁定座位
        seat_lock_system.lock("A1", "user1")
        
        # 在另一个实例中验证锁定状态
        assert instance2.is_locked("A1") == True
        
        # 清理
        seat_lock_system.clear_all_locks()

if __name__ == "__main__":
    pytest.main(["-v", __file__])