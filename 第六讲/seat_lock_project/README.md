# 座位锁定系统

## 项目概述

座位锁定系统是一个用于管理和控制座位锁定状态的Python库，支持超时自动释放、延长锁定时间、并发控制等功能。该系统可以应用于电影院、剧院、会议室预订等场景。

## 环境配置

### 1. 安装插件（VS Code）
- Python
- Jupyter
- Test Explorer UI

### 2. 创建虚拟环境
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
.\venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 项目目录结构
```
seat_lock_project/
├── app/
│   ├── __init__.py
│   └── seat_lock.py      # 座位锁定系统核心实现
├── tests/
│   ├── __init__.py
│   └── test_seat_lock.py # 测试脚本
├── pytest.ini            # pytest配置文件
├── requirements.txt      # 项目依赖
└── README.md             # 项目说明文档
```

## 快速开始

### 基本使用示例

```python
from app.seat_lock import seat_lock_system

# 锁定座位
success = seat_lock_system.lock("A1", "user123")
print(f"锁定结果: {success}")

# 检查座位状态
is_locked = seat_lock_system.is_locked("A1")
print(f"座位A1是否被锁定: {is_locked}")

# 获取锁定信息
lock_info = seat_lock_system.get_lock_info("A1")
print(f"锁定信息: {lock_info}")

# 延长锁定时间
extend_success = seat_lock_system.extend_lock("A1", "user123", 30)
print(f"延长锁定结果: {extend_success}")

# 解锁座位
unlock_success = seat_lock_system.unlock("A1", "user123")
print(f"解锁结果: {unlock_success}")
```

### 单例模式 vs 实例模式

```python
# 使用单例模式（推荐）
from app.seat_lock import seat_lock_system

# 创建新实例（自定义配置）
from app.seat_lock import SeatLockSystem
custom_lock = SeatLockSystem(timeout=120)  # 120秒超时
```

## API 文档

### SeatLockSystem 类

#### 初始化方法
```python
def __init__(self, timeout: int = 60)
```
- `timeout`: 锁定超时时间（秒），默认60秒

#### 锁定座位
```python
def lock(self, seat_id: str, user: str) -> bool
```
- `seat_id`: 座位标识符
- `user`: 用户标识符
- 返回: 锁定成功返回True，否则返回False

#### 检查座位状态
```python
def is_locked(self, seat_id: str) -> bool
```
- `seat_id`: 座位标识符
- 返回: 座位被锁定且未过期返回True，否则返回False

#### 解锁座位
```python
def unlock(self, seat_id: str, user: str) -> bool
```
- `seat_id`: 座位标识符
- `user`: 用户标识符
- 返回: 解锁成功返回True，否则返回False

#### 获取锁定信息
```python
def get_lock_info(self, seat_id: str) -> Optional[Dict[str, any]]
```
- `seat_id`: 座位标识符
- 返回: 锁定信息字典或None

#### 延长锁定时间
```python
def extend_lock(self, seat_id: str, user: str, extend_time: int = 30) -> bool
```
- `seat_id`: 座位标识符
- `user`: 用户标识符
- `extend_time`: 延长时间（秒）
- 返回: 延长成功返回True，否则返回False

#### 获取所有锁定座位
```python
def get_all_locked_seats(self) -> Dict[str, Dict[str, any]]
```
- 返回: 所有锁定座位的信息字典

#### 清除所有锁定
```python
def clear_all_locks(self) -> int
```
- 返回: 被清除的锁定数量

## 测试

### 运行测试
```bash
# 运行所有测试
pytest

# 生成HTML报告
pytest --html=report.html --self-contained-html

# 查看代码覆盖率
pytest --cov=app tests/
```

### 测试用例说明

测试脚本包含以下测试场景：
1. **基本功能测试**: 锁定、过期、重新锁定
2. **并发控制测试**: 多用户竞争锁定
3. **边界条件测试**: 无效参数、异常处理
4. **扩展功能测试**: 延长锁定、解锁、信息查询
5. **单例模式测试**: 确保实例唯一性

### 在VS Code中运行测试

1. 按 `Ctrl+Shift+P` 打开命令面板
2. 输入 `Python: Configure Tests`
3. 选择 `pytest`
4. 选择 `tests/` 目录
5. 在测试资源管理器中运行测试

## 实际应用场景

### 电影院座位预订
```python
def book_seat(user_id: str, seat_id: str) -> bool:
    """预订电影院座位"""
    # 尝试锁定座位
    if seat_lock_system.lock(seat_id, user_id):
        # 锁定成功，创建订单
        create_order(user_id, seat_id)
        return True
    return False
```

### 会议室预订系统
```python
def reserve_meeting_room(room_id: str, user_id: str, duration: int) -> bool:
    """预订会议室"""
    # 使用会议室ID作为座位ID
    if seat_lock_system.lock(room_id, user_id):
        # 延长锁定时间以匹配会议时长
        seat_lock_system.extend_lock(room_id, user_id, duration * 60 - 60)
        return True
    return False
```

## 性能优化

### 过期清理机制
- 自动清理过期锁定，避免内存泄漏
- 每次操作前检查并清理过期项

### 并发控制
- 使用字典作为底层数据结构，保证O(1)操作效率
- 支持高并发场景下的安全访问

## 错误处理

系统会抛出以下异常：
- `ValueError`: 参数无效或为空
- 所有公共方法都有完善的参数验证

## 版本历史

### v1.0.0 (2024-12-20)
- 初始版本发布
- 基本座位锁定功能
- 超时自动释放
- 完整的测试覆盖

## 贡献指南

1. Fork 项目
2. 创建特性分支
3. 提交代码
4. 运行测试确保通过
5. 创建Pull Request

## 许可证

本项目采用 MIT 许可证。

## 联系方式

如有问题或建议，请联系项目维护者。