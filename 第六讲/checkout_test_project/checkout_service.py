# checkout_service.py
"""
微服务 checkout 服务
提供购物车结算功能，计算商品总价
"""

from flask import Flask, request, jsonify
import logging
from typing import List, Dict, Optional
import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('checkout_service')

app = Flask(__name__)

# 模拟商品数据库
PRODUCT_DATABASE = {
    "prod1": {"name": "iPhone 15", "price": 8999.00},
    "prod2": {"name": "AirPods Pro", "price": 1999.00},
    "prod3": {"name": "MacBook Pro", "price": 18999.00},
    "prod4": {"name": "iPad Air", "price": 4799.00},
    "prod5": {"name": "Apple Watch", "price": 3199.00}
}

def validate_item(item: Dict) -> Optional[str]:
    """
    验证商品项的有效性
    
    Args:
        item: 商品项字典
        
    Returns:
        如果无效返回错误信息，否则返回None
    """
    if not isinstance(item, dict):
        return "商品项必须是对象"
    
    # 检查必填字段
    required_fields = ["product_id", "quantity", "price"]
    for field in required_fields:
        if field not in item:
            return f"缺少必填字段: {field}"
    
    # 验证数据类型
    if not isinstance(item["product_id"], str):
        return "product_id必须是字符串"
    
    if not isinstance(item["quantity"], int) or item["quantity"] <= 0:
        return "quantity必须是正整数"
    
    if not isinstance(item["price"], (int, float)) or item["price"] < 0:
        return "price必须是非负数字"
    
    # 验证商品是否存在于数据库（可选）
    if item["product_id"] in PRODUCT_DATABASE:
        db_price = PRODUCT_DATABASE[item["product_id"]]["price"]
        if abs(item["price"] - db_price) > 0.01:  # 允许0.01的精度误差
            return f"商品价格不匹配，数据库价格: {db_price}"
    
    return None

def calculate_total(items: List[Dict]) -> float:
    """
    计算商品总价
    
    Args:
        items: 商品列表
        
    Returns:
        商品总价
    """
    total = 0.0
    for item in items:
        total += item["price"] * item["quantity"]
    return round(total, 2)

@app.route("/checkout", methods=["POST"])
def checkout():
    """
    结算接口
    POST /checkout
    请求体: {"items": [{"product_id": "prod1", "quantity": 2, "price": 8999.00}, ...]}
    """
    try:
        # 获取请求数据
        data = request.get_json()
        if not data:
            logger.warning("请求体为空")
            return jsonify({"error": "请求体必须是JSON格式"}), 400
        
        # 提取商品列表
        items = data.get("items", [])
        logger.info(f"收到结算请求，商品数量: {len(items)}")
        
        # 验证商品列表
        if not items:
            logger.warning("购物车为空")
            return jsonify({"error": "empty cart"}), 400
        
        # 验证每个商品项
        for i, item in enumerate(items):
            error = validate_item(item)
            if error:
                logger.error(f"商品项 {i+1} 验证失败: {error}")
                return jsonify({"error": f"商品 {i+1} 无效: {error}"}), 400
        
        # 计算总价
        total = calculate_total(items)
        logger.info(f"结算成功，总价: {total}")
        
        # 返回结果
        return jsonify({
            "total": total,
            "status": "ok",
            "item_count": len(items),
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        logger.error(f"结算过程发生错误: {str(e)}", exc_info=True)
        return jsonify({"error": "internal server error"}), 500

@app.route("/health", methods=["GET"])
def health_check():
    """健康检查接口"""
    return jsonify({"status": "healthy", "service": "checkout"}), 200

@app.route("/products", methods=["GET"])
def get_products():
    """获取商品列表接口"""
    return jsonify({"products": PRODUCT_DATABASE}), 200

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)