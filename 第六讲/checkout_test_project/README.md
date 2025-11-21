# 微服务 Checkout 系统测试项目

## 项目概述
为微服务 checkout 编写的系统测试计划与脚本，验证结算功能的正确性、稳定性和安全性。

## 项目结构
```
checkout_test_project/
├── checkout_service_simple.py  # 精简版checkout服务
├── test_checkout.py           # 自动化测试脚本
├── test_plan.md               # 系统测试计划
├── requirements.txt           # 项目依赖
└── README.md                  # 项目说明
```

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动服务
```bash
python checkout_service_simple.py
```
服务将运行在 http://localhost:5000

### 3. 运行测试
```bash
# 运行所有测试
pytest test_checkout.py -v

# 生成HTML报告
pytest test_checkout.py --html=test_report.html
```

## 测试用例覆盖

### 功能测试
- TC001: 正常结算测试
- TC002: 空购物车测试  
- TC003: 单商品结算测试
- TC005: 零价格测试
- TC006: 最大数量测试
- TC007: 小数价格测试

### 异常测试
- TC009: 缺少字段测试
- TC010: 无效数据类型测试

### 性能测试
- TC012: 响应时间测试
- TC013: 并发请求测试

## API接口说明

### 结算接口
- **URL**: /checkout
- **Method**: POST
- **Content-Type**: application/json
- **请求体**:
  ```json
  {
      "items": [
          {"product_id": "prod1", "quantity": 2, "price": 8999.00},
          {"product_id": "prod2", "quantity": 1, "price": 1999.00}
      ]
  }
  ```
- **成功响应** (200):
  ```json
  {
      "total": 19997.0,
      "status": "ok"
  }
  ```
- **错误响应** (400):
  ```json
  {
      "error": "empty cart"
  }
  ```

### 健康检查接口
- **URL**: /health
- **Method**: GET
- **成功响应** (200):
  ```json
  {
      "status": "healthy"
  }
  ```

## 测试结果
- **测试用例总数**: 10个
- **预期通过率**: 100%
- **平均响应时间**: <100ms
- **并发处理能力**: 10 TPS