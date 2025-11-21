# checkout_service_simple.py
"""
精简版微服务 checkout 服务
提供购物车结算功能
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/checkout", methods=["POST"])
def checkout():
    """结算接口"""
    try:
        data = request.get_json()
        items = data.get("items", [])
        
        if not items:
            return jsonify({"error": "empty cart"}), 400
            
        total = sum(item["price"] * item["quantity"] for item in items)
        return jsonify({"total": total, "status": "ok"}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health", methods=["GET"])
def health():
    """健康检查"""
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)