# Locust 负载测试 - 使用说明

## 文件说明
- `test_locust.py`: Locust 测试脚本，模拟 100 用户并发请求 `/order` 接口

## 前置条件

### 1. 确保 Flask 应用正在运行
```powershell
cd 'd:\vs\test\第四讲\订单系统app'
python app.py
```
Flask 应在 `http://127.0.0.1:5000` 启动

### 2. 安装 Locust

如果遇到网络/代理问题无法安装 locust，请尝试以下方法之一：

**方法 A: 使用国内镜像源**
```powershell
python -m pip install locust -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**方法 B: 临时禁用代理**
```powershell
$env:http_proxy=''; $env:https_proxy=''
python -m pip install locust
```

**方法 C: 使用豆瓣镜像**
```powershell
python -m pip install locust -i https://pypi.douban.com/simple
```

## 运行 Locust 测试

### Web UI 模式（推荐）
```powershell
cd 'd:\vs\test\第四讲\locust'
locust -f test_locust.py
```

然后在浏览器打开: `http://localhost:8089`
- 输入用户数（例如: 100）
- 输入每秒启动用户数（例如: 10）
- 输入目标主机: `http://127.0.0.1:5000`
- 点击 "Start swarming" 开始测试

### Headless 模式（命令行）
```powershell
cd 'd:\vs\test\第四讲\locust'
locust -f test_locust.py --host http://127.0.0.1:5000 --users 100 --spawn-rate 10 --run-time 1m --headless
```

参数说明:
- `--users 100`: 模拟 100 个并发用户
- `--spawn-rate 10`: 每秒启动 10 个用户
- `--run-time 1m`: 运行 1 分钟
- `--headless`: 无 Web UI，直接在终端显示结果

## 测试脚本说明

`test_locust.py` 模拟用户行为:
- 每个用户在请求之间等待 1-3 秒（`wait_time = between(1, 3)`）
- 发送 POST 请求到 `/order` 接口
- 请求体: `{"item": "book", "qty": 1}`

## 预期结果

测试运行时可观察:
- RPS (Requests per Second): 每秒请求数
- 响应时间分布 (p50, p95, p99)
- 失败率
- 并发用户数变化

## 故障排查

**如果显示连接失败:**
- 确认 Flask 应用在 `http://127.0.0.1:5000` 正常运行
- 在浏览器访问 `http://127.0.0.1:5000/order` 测试连通性

**如果 locust 命令找不到:**
- 确认已安装: `python -m pip show locust`
- 尝试使用: `python -m locust -f test_locust.py`

**如果库存耗尽导致失败率上升:**
- 重启 Flask 应用以重置库存
- 或修改 `test_locust.py` 中的 `qty` 为更小的值
