# test_checkout.py
"""
微服务 checkout 系统测试脚本
精简版自动化测试用例
"""

import pytest
import requests
import json
import time
import threading
from concurrent.futures import ThreadPoolExecutor

# 测试配置
BASE_URL = "http://localhost:5000"
CHECKOUT_ENDPOINT = "/checkout"
HEALTH_ENDPOINT = "/health"

# 测试数据
TEST_DATA = {
    "valid_items": {
        "items": [
            {"product_id": "prod1", "quantity": 2, "price": 8999.00},
            {"product_id": "prod2", "quantity": 1, "price": 1999.00}
        ]
    },
    "single_item": {
        "items": [
            {"product_id": "prod3", "quantity": 1, "price": 18999.00}
        ]
    },
    "empty_cart": {"items": []},
    "zero_price": {
        "items": [
            {"product_id": "prod4", "quantity": 5, "price": 0.00}
        ]
    },
    "large_quantity": {
        "items": [
            {"product_id": "prod5", "quantity": 1000, "price": 3199.00}
        ]
    },
    "decimal_price": {
        "items": [
            {"product_id": "prod1", "quantity": 3, "price": 8999.99}
        ]
    },
    "missing_price": {
        "items": [
            {"product_id": "prod1", "quantity": 2}  # 缺少price字段
        ]
    },
    "invalid_quantity": {
        "items": [
            {"product_id": "prod1", "quantity": "two", "price": 8999.00}  # 数量为字符串
        ]
    },
    "negative_quantity": {
        "items": [
            {"product_id": "prod1", "quantity": -1, "price": 8999.00}  # 负数量
        ]
    }
}

class TestCheckoutService:
    """Checkout服务测试类"""
    
    @classmethod
    def setup_class(cls):
        """测试类初始化"""
        print("=" * 60)
        print("开始执行 Checkout 服务测试")
        print(f"测试环境: {BASE_URL}")
        print("=" * 60)
        
        # 等待服务启动
        cls.wait_for_service()
    
    @classmethod
    def teardown_class(cls):
        """测试类清理"""
        print("\n" + "=" * 60)
        print("Checkout 服务测试执行完成")
        print("=" * 60)
    
    @classmethod
    def wait_for_service(cls, timeout=30):
        """等待服务启动"""
        print("等待服务启动...")
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                response = requests.get(f"{BASE_URL}{HEALTH_ENDPOINT}")
                if response.status_code == 200:
                    print("服务已启动，开始测试")
                    return True
            except requests.exceptions.ConnectionError:
                pass
            time.sleep(1)
        
        raise Exception(f"服务在{timeout}秒内未启动")
    
    def calculate_expected_total(self, items):
        """计算预期总价"""
        return sum(item["price"] * item["quantity"] for item in items)
    
    def test_001_normal_checkout(self):
        """TC001: 正常结算测试"""
        print("\n测试用例 TC001: 正常结算测试")
        
        # 发送请求
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["valid_items"],
            headers={"Content-Type": "application/json"}
        )
        
        # 验证响应
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        result = response.json()
        expected_total = self.calculate_expected_total(TEST_DATA["valid_items"]["items"])
        
        assert result["status"] == "ok", "响应状态应为ok"
        assert result["total"] == expected_total, f"总价计算错误，预期{expected_total}，实际{result['total']}"
        
        print("✓ TC001 测试通过")
    
    def test_002_empty_cart(self):
        """TC002: 空购物车测试"""
        print("\n测试用例 TC002: 空购物车测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["empty_cart"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400, f"预期状态码400，实际得到{response.status_code}"
        
        result = response.json()
        assert "error" in result, "响应应包含错误信息"
        assert result["error"] == "empty cart", f"错误信息应为'empty cart'，实际为{result['error']}"
        
        print("✓ TC002 测试通过")
    
    def test_003_single_item_checkout(self):
        """TC003: 单商品结算测试"""
        print("\n测试用例 TC003: 单商品结算测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["single_item"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        result = response.json()
        expected_total = self.calculate_expected_total(TEST_DATA["single_item"]["items"])
        
        assert result["total"] == expected_total, f"总价计算错误，预期{expected_total}，实际{result['total']}"
        
        print("✓ TC003 测试通过")
    
    def test_004_zero_price_items(self):
        """TC005: 零价格测试"""
        print("\n测试用例 TC005: 零价格测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["zero_price"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        result = response.json()
        assert result["total"] == 0.0, f"零价格商品总价应为0，实际为{result['total']}"
        
        print("✓ TC005 测试通过")
    
    def test_005_large_quantity(self):
        """TC006: 最大数量测试"""
        print("\n测试用例 TC006: 最大数量测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["large_quantity"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        result = response.json()
        expected_total = self.calculate_expected_total(TEST_DATA["large_quantity"]["items"])
        
        assert result["total"] == expected_total, f"大数量商品总价计算错误"
        
        print("✓ TC006 测试通过")
    
    def test_006_decimal_price(self):
        """TC007: 小数价格测试"""
        print("\n测试用例 TC007: 小数价格测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["decimal_price"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        result = response.json()
        expected_total = self.calculate_expected_total(TEST_DATA["decimal_price"]["items"])
        
        # 允许浮点数计算的微小误差
        assert abs(result["total"] - expected_total) < 0.01, f"小数价格计算错误"
        
        print("✓ TC007 测试通过")
    
    def test_007_missing_fields(self):
        """TC009: 缺少字段测试"""
        print("\n测试用例 TC009: 缺少字段测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["missing_price"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 500, f"预期状态码500，实际得到{response.status_code}"
        print("✓ TC009 测试通过")
    
    def test_008_invalid_data_type(self):
        """TC010: 无效数据类型测试"""
        print("\n测试用例 TC010: 无效数据类型测试")
        
        response = requests.post(
            f"{BASE_URL}{CHECKOUT_ENDPOINT}",
            json=TEST_DATA["invalid_quantity"],
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 500, f"预期状态码500，实际得到{response.status_code}"
        print("✓ TC010 测试通过")
    
    def test_009_response_time(self):
        """TC012: 响应时间测试"""
        print("\n测试用例 TC012: 响应时间测试")
        
        total_times = []
        for _ in range(10):
            start_time = time.time()
            requests.post(
                f"{BASE_URL}{CHECKOUT_ENDPOINT}",
                json=TEST_DATA["valid_items"],
                headers={"Content-Type": "application/json"}
            )
            response_time = (time.time() - start_time) * 1000  # 转换为毫秒
            total_times.append(response_time)
        
        avg_time = sum(total_times) / len(total_times)
        max_time = max(total_times)
        
        print(f"平均响应时间: {avg_time:.2f}ms")
        print(f"最大响应时间: {max_time:.2f}ms")
        
        assert avg_time < 100, f"平均响应时间超过100ms，实际为{avg_time:.2f}ms"
        assert max_time < 500, f"最大响应时间超过500ms，实际为{max_time:.2f}ms"
        
        print("✓ TC012 测试通过")
    
    def test_010_concurrent_requests(self):
        """TC013: 并发请求测试"""
        print("\n测试用例 TC013: 并发请求测试")
        
        def send_request():
            """发送单个请求"""
            try:
                response = requests.post(
                    f"{BASE_URL}{CHECKOUT_ENDPOINT}",
                    json=TEST_DATA["valid_items"],
                    headers={"Content-Type": "application/json"},
                    timeout=5
                )
                return response.status_code == 200
            except Exception as e:
                print(f"并发请求失败: {e}")
                return False
        
        # 模拟10个并发请求
        with ThreadPoolExecutor(max_workers=10) as executor:
            results = executor.map(send_request, range(10))
        
        success_count = sum(results)
        print(f"并发请求总数: 10")
        print(f"成功请求数: {success_count}")
        
        assert success_count == 10, f"并发请求成功率不足，预期10个成功，实际{success_count}个"
        
        print("✓ TC013 测试通过")

if __name__ == "__main__":
    pytest.main(["-v", __file__])