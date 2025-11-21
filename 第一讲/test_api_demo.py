"""
API测试演示脚本
使用 requests 库测试公共API - JSONPlaceholder
模拟Postman的API测试功能
"""

import requests
import json
import time


def print_section(title):
    """打印分隔线"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)


def test_get_users():
    """测试1: 获取用户列表 (GET请求)"""
    print_section("测试1: 获取用户列表")
    
    url = "https://jsonplaceholder.typicode.com/users"
    start_time = time.time()
    
    response = requests.get(url)
    response_time = (time.time() - start_time) * 1000  # 转换为毫秒
    
    print(f"URL: {url}")
    print(f"方法: GET")
    print(f"状态码: {response.status_code}")
    print(f"响应时间: {response_time:.2f}ms")
    
    # 验证测试
    tests_passed = 0
    tests_total = 0
    
    # 测试1: 状态码
    tests_total += 1
    if response.status_code == 200:
        print("✓ 状态码为 200")
        tests_passed += 1
    else:
        print(f"✗ 状态码应为 200，实际为 {response.status_code}")
    
    # 测试2: 响应时间
    tests_total += 1
    if response_time < 2000:
        print(f"✓ 响应时间小于 2000ms")
        tests_passed += 1
    else:
        print(f"✗ 响应时间过长: {response_time:.2f}ms")
    
    # 测试3: 响应是数组
    tests_total += 1
    data = response.json()
    if isinstance(data, list):
        print("✓ 响应是一个数组")
        tests_passed += 1
    else:
        print("✗ 响应不是数组")
    
    # 测试4: 用户数量
    tests_total += 1
    if len(data) == 10:
        print(f"✓ 用户数量为 10")
        tests_passed += 1
    else:
        print(f"✗ 用户数量应为 10，实际为 {len(data)}")
    
    # 测试5: 第一个用户有必需字段
    tests_total += 1
    if data and all(key in data[0] for key in ['id', 'name', 'email']):
        print("✓ 用户对象包含必需字段 (id, name, email)")
        tests_passed += 1
    else:
        print("✗ 用户对象缺少必需字段")
    
    print(f"\n测试结果: {tests_passed}/{tests_total} 通过")
    print(f"第一个用户: {data[0]['name']} ({data[0]['email']})")
    
    return tests_passed, tests_total


def test_get_single_user():
    """测试2: 获取单个用户 (GET请求)"""
    print_section("测试2: 获取单个用户")
    
    url = "https://jsonplaceholder.typicode.com/users/1"
    response = requests.get(url)
    
    print(f"URL: {url}")
    print(f"方法: GET")
    print(f"状态码: {response.status_code}")
    
    tests_passed = 0
    tests_total = 0
    
    # 测试1: 状态码
    tests_total += 1
    if response.status_code == 200:
        print("✓ 状态码为 200")
        tests_passed += 1
    else:
        print(f"✗ 状态码错误")
    
    # 测试2: 用户ID
    tests_total += 1
    data = response.json()
    if data.get('id') == 1:
        print("✓ 用户ID为 1")
        tests_passed += 1
    else:
        print(f"✗ 用户ID错误")
    
    # 测试3: 用户名存在
    tests_total += 1
    if data.get('name'):
        print(f"✓ 用户名称存在: {data['name']}")
        tests_passed += 1
    else:
        print("✗ 用户名称不存在")
    
    print(f"\n测试结果: {tests_passed}/{tests_total} 通过")
    
    return tests_passed, tests_total


def test_create_post():
    """测试3: 创建新帖子 (POST请求)"""
    print_section("测试3: 创建新帖子")
    
    url = "https://jsonplaceholder.typicode.com/posts"
    headers = {"Content-Type": "application/json"}
    payload = {
        "title": "测试标题",
        "body": "这是测试内容",
        "userId": 1
    }
    
    print(f"URL: {url}")
    print(f"方法: POST")
    print(f"请求体: {json.dumps(payload, ensure_ascii=False)}")
    
    response = requests.post(url, json=payload, headers=headers)
    
    print(f"状态码: {response.status_code}")
    
    tests_passed = 0
    tests_total = 0
    
    # 测试1: 状态码
    tests_total += 1
    if response.status_code == 201:
        print("✓ 状态码为 201 (Created)")
        tests_passed += 1
    else:
        print(f"✗ 状态码应为 201，实际为 {response.status_code}")
    
    # 测试2: 返回的对象包含ID
    tests_total += 1
    data = response.json()
    if 'id' in data:
        print(f"✓ 返回的对象包含ID: {data['id']}")
        tests_passed += 1
    else:
        print("✗ 返回的对象不包含ID")
    
    # 测试3: 标题匹配
    tests_total += 1
    if data.get('title') == payload['title']:
        print("✓ 标题匹配")
        tests_passed += 1
    else:
        print("✗ 标题不匹配")
    
    # 测试4: 内容匹配
    tests_total += 1
    if data.get('body') == payload['body']:
        print("✓ 内容匹配")
        tests_passed += 1
    else:
        print("✗ 内容不匹配")
    
    print(f"\n测试结果: {tests_passed}/{tests_total} 通过")
    print(f"创建的帖子: {json.dumps(data, ensure_ascii=False, indent=2)}")
    
    return tests_passed, tests_total


def test_not_found():
    """测试4: 获取不存在的资源 (负面测试)"""
    print_section("测试4: 获取不存在的资源 (负面测试)")
    
    url = "https://jsonplaceholder.typicode.com/users/999"
    response = requests.get(url)
    
    print(f"URL: {url}")
    print(f"方法: GET")
    print(f"状态码: {response.status_code}")
    
    tests_passed = 0
    tests_total = 0
    
    # 测试1: 状态码404
    tests_total += 1
    if response.status_code == 404:
        print("✓ 状态码为 404 (Not Found)")
        tests_passed += 1
    else:
        print(f"✗ 状态码应为 404，实际为 {response.status_code}")
    
    # 测试2: 响应体为空对象
    tests_total += 1
    data = response.json()
    if len(data) == 0:
        print("✓ 响应体为空对象")
        tests_passed += 1
    else:
        print(f"✗ 响应体不为空: {data}")
    
    print(f"\n测试结果: {tests_passed}/{tests_total} 通过")
    
    return tests_passed, tests_total


def main():
    """主函数"""
    print("\n" + "="*60)
    print("  API 测试演示 - 模拟 Postman 功能")
    print("  测试目标: JSONPlaceholder 公共API")
    print("="*60)
    
    total_passed = 0
    total_tests = 0
    
    try:
        # 运行所有测试
        passed, total = test_get_users()
        total_passed += passed
        total_tests += total
        
        passed, total = test_get_single_user()
        total_passed += passed
        total_tests += total
        
        passed, total = test_create_post()
        total_passed += passed
        total_tests += total
        
        passed, total = test_not_found()
        total_passed += passed
        total_tests += total
        
        # 总结
        print_section("测试总结")
        print(f"总测试用例: {total_tests}")
        print(f"通过: {total_passed}")
        print(f"失败: {total_tests - total_passed}")
        print(f"通过率: {(total_passed/total_tests*100):.1f}%")
        
        if total_passed == total_tests:
            print("\n✅ 所有API测试通过！")
        else:
            print(f"\n⚠️ 有 {total_tests - total_passed} 个测试失败")
        
    except requests.exceptions.RequestException as e:
        print(f"\n❌ 网络错误: {e}")
        print("请检查网络连接或API服务是否可用")
    except Exception as e:
        print(f"\n❌ 错误: {e}")


if __name__ == "__main__":
    main()
