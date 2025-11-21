# app/seat_lock.py
"""
座位锁定系统
用于管理和控制座位的锁定状态，支持超时自动释放功能
"""

import time
from typing import Dict, Optional, Tuple

class SeatLockSystem:
    """座位锁定系统类"""
    
    def __init__(self, timeout: int = 60):
        """
        初始化座位锁定系统
        
        Args:
            timeout: 锁定超时时间（秒），默认60秒
        """
        self.locked_seats: Dict[str, Dict[str, float]] = {}  # {座位ID: {'user': 用户标识, 'expire': 过期时间戳}}
        self.timeout = timeout
        self.last_cleanup_time = time.time()
    
    def lock(self, seat_id: str, user: str) -> bool:
        """
        锁定指定座位
        
        Args:
            seat_id: 座位标识符
            user: 用户标识符
            
        Returns:
            如果锁定成功返回True，否则返回False
        """
        if not seat_id or not user:
            raise ValueError("座位ID和用户标识不能为空")
            
        self._cleanup_expired_locks()
        
        current_time = time.time()
        
        # 检查座位是否已被锁定且未过期
        if seat_id in self.locked_seats:
            seat_info = self.locked_seats[seat_id]
            if seat_info['expire'] > current_time:
                # 座位已被锁定且未过期
                return False
        
        # 锁定座位
        self.locked_seats[seat_id] = {
            'user': user,
            'expire': current_time + self.timeout
        }
        return True
    
    def is_locked(self, seat_id: str) -> bool:
        """
        检查座位是否被锁定
        
        Args:
            seat_id: 座位标识符
            
        Returns:
            如果座位被锁定且未过期返回True，否则返回False
        """
        if not seat_id:
            raise ValueError("座位ID不能为空")
            
        self._cleanup_expired_locks()
        
        if seat_id in self.locked_seats:
            seat_info = self.locked_seats[seat_id]
            return seat_info['expire'] > time.time()
        return False
    
    def unlock(self, seat_id: str, user: str) -> bool:
        """
        解锁指定座位
        
        Args:
            seat_id: 座位标识符
            user: 用户标识符
            
        Returns:
            如果解锁成功返回True，否则返回False
        """
        if not seat_id or not user:
            raise ValueError("座位ID和用户标识不能为空")
            
        self._cleanup_expired_locks()
        
        if seat_id in self.locked_seats:
            seat_info = self.locked_seats[seat_id]
            if seat_info['user'] == user:
                del self.locked_seats[seat_id]
                return True
        return False
    
    def get_lock_info(self, seat_id: str) -> Optional[Dict[str, any]]:
        """
        获取座位锁定信息
        
        Args:
            seat_id: 座位标识符
            
        Returns:
            锁定信息字典，包含用户和剩余时间，未锁定则返回None
        """
        if not seat_id:
            raise ValueError("座位ID不能为空")
            
        self._cleanup_expired_locks()
        
        if seat_id in self.locked_seats:
            seat_info = self.locked_seats[seat_id]
            remaining_time = max(0, seat_info['expire'] - time.time())
            return {
                'user': seat_info['user'],
                'expire_time': seat_info['expire'],
                'remaining_time': round(remaining_time, 2),
                'is_expired': remaining_time == 0
            }
        return None
    
    def extend_lock(self, seat_id: str, user: str, extend_time: int = 30) -> bool:
        """
        延长座位锁定时间
        
        Args:
            seat_id: 座位标识符
            user: 用户标识符
            extend_time: 延长时间（秒），默认30秒
            
        Returns:
            如果延长成功返回True，否则返回False
        """
        if not seat_id or not user:
            raise ValueError("座位ID和用户标识不能为空")
        if extend_time <= 0:
            raise ValueError("延长时间必须大于0")
            
        self._cleanup_expired_locks()
        
        if seat_id in self.locked_seats:
            seat_info = self.locked_seats[seat_id]
            if seat_info['user'] == user and seat_info['expire'] > time.time():
                seat_info['expire'] += extend_time
                return True
        return False
    
    def get_all_locked_seats(self) -> Dict[str, Dict[str, any]]:
        """
        获取所有被锁定的座位信息
        
        Returns:
            所有锁定座位的信息字典
        """
        self._cleanup_expired_locks()
        
        result = {}
        for seat_id, seat_info in self.locked_seats.items():
            remaining_time = max(0, seat_info['expire'] - time.time())
            result[seat_id] = {
                'user': seat_info['user'],
                'expire_time': seat_info['expire'],
                'remaining_time': round(remaining_time, 2)
            }
        return result
    
    def _cleanup_expired_locks(self) -> None:
        """清理过期的锁定"""
        current_time = time.time()
        expired_seats = [
            seat_id for seat_id, seat_info in self.locked_seats.items()
            if seat_info['expire'] <= current_time
        ]
        
        for seat_id in expired_seats:
            del self.locked_seats[seat_id]
    
    def clear_all_locks(self) -> int:
        """
        清除所有锁定
        
        Returns:
            被清除的锁定数量
        """
        lock_count = len(self.locked_seats)
        self.locked_seats.clear()
        return lock_count

# 单例模式的座位锁定系统
seat_lock_system = SeatLockSystem()