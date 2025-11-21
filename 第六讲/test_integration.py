# test_integration.py
"""
第六讲课后作业：集成测试脚本
功能：测试电商平台用户登录模块的集成功能
"""

import pytest
import requests
import json
from datetime import datetime

class TestLoginIntegration:
    """登录模块集成测试类"""
    
    def setup_class(self):
        """测试类初始化"""
        self.base_url = "http://localhost:5000"
        self.session = requests.Session()
        self.test_data = {
            'valid_user': {'username': 'admin', 'password': 'admin123'},
            'invalid_user': {'username': 'invalid', 'password': 'wrongpass'},
            'empty_user': {'username': '', 'password': 'admin123'},
            'empty_password': {'username': 'admin', 'password': ''},
            'locked_user': {'username': 'locked', 'password': 'password123'}
        }
        print("=" * 60)
        print("开始执行登录模块集成测试")
        print(f"测试环境: {self.base_url}")
        print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
    
    def teardown_class(self):
        """测试类清理"""
        self.session.close()
        print("\n" + "=" * 60)
        print("登录模块集成测试执行完成")
        print("=" * 60)
    
    def test_login_page_accessibility(self):
        """测试登录页面可访问性"""
        """
        测试用例ID: INT-001
        测试目的: 验证登录页面能够正常访问
        测试步骤: 
            1. 发送GET请求访问登录页面
            2. 检查响应状态码
            3. 检查页面内容是否包含登录相关元素
        预期结果: 
            - 响应状态码为200
            - 页面包含"用户登录"标题
            - 页面包含用户名和密码输入框
            - 页面包含登录按钮
        """
        print("\n测试用例 INT-001: 测试登录页面可访问性")
        
        response = self.session.get(f"{self.base_url}/login")
        
        # 验证响应状态码
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        # 验证页面内容
        page_content = response.text
        assert "用户登录" in page_content, "页面不包含'用户登录'标题"
        assert 'name="username"' in page_content, "页面不包含用户名输入框"
        assert 'name="password"' in page_content, "页面不包含密码输入框"
        assert '<button type="submit">' in page_content, "页面不包含登录按钮"
        
        print("✓ 登录页面可正常访问")
    
    def test_valid_user_login(self):
        """测试有效用户登录"""
        """
        测试用例ID: INT-002
        测试目的: 验证有效用户能够成功登录
        测试步骤:
            1. 访问登录页面
            2. 输入有效的用户名和密码
            3. 提交登录表单
            4. 验证登录结果
        预期结果:
            - 登录成功
            - 重定向到首页
            - 页面显示欢迎信息
            - 包含退出登录链接
        """
        print("\n测试用例 INT-002: 测试有效用户登录")
        
        # 准备登录数据
        login_data = self.test_data['valid_user']
        
        # 发送登录请求
        response = self.session.post(
            f"{self.base_url}/login",
            data=login_data,
            allow_redirects=True
        )
        
        # 验证登录结果
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        assert "欢迎" in response.text, "登录后页面不包含欢迎信息"
        assert login_data['username'] in response.text, f"页面不包含用户名{login_data['username']}"
        assert "退出登录" in response.text, "页面不包含退出登录链接"
        
        print(f"✓ 有效用户{login_data['username']}登录成功")
    
    def test_invalid_user_login(self):
        """测试无效用户登录"""
        """
        测试用例ID: INT-003
        测试目的: 验证无效用户登录失败
        测试步骤:
            1. 访问登录页面
            2. 输入无效的用户名和密码
            3. 提交登录表单
            4. 验证错误信息
        预期结果:
            - 登录失败
            - 停留在登录页面
            - 显示错误提示信息
        """
        print("\n测试用例 INT-003: 测试无效用户登录")
        
        # 准备登录数据
        login_data = self.test_data['invalid_user']
        
        # 发送登录请求
        response = self.session.post(
            f"{self.base_url}/login",
            data=login_data,
            allow_redirects=True
        )
        
        # 验证登录结果
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        assert "用户登录" in response.text, "未停留在登录页面"
        assert "用户名或密码错误" in response.text, "未显示错误提示信息"
        
        print(f"✓ 无效用户{login_data['username']}登录失败，错误提示正确")
    
    def test_empty_username_login(self):
        """测试空用户名登录"""
        """
        测试用例ID: INT-004
        测试目的: 验证空用户名登录验证
        测试步骤:
            1. 访问登录页面
            2. 输入空用户名和有效密码
            3. 提交登录表单
            4. 验证表单验证
        预期结果:
            - 表单验证阻止提交
            - 浏览器显示必填项提示
        """
        print("\n测试用例 INT-004: 测试空用户名登录")
        
        # 准备登录数据
        login_data = self.test_data['empty_user']
        
        # 发送登录请求
        response = self.session.post(
            f"{self.base_url}/login",
            data=login_data,
            allow_redirects=True
        )
        
        # 验证登录结果
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        assert "用户登录" in response.text, "未停留在登录页面"
        
        # 检查是否有前端验证提示（这里检查required属性）
        assert 'required' in response.text, "用户名输入框缺少必填验证"
        
        print("✓ 空用户名登录验证有效")
    
    def test_empty_password_login(self):
        """测试空密码登录"""
        """
        测试用例ID: INT-005
        测试目的: 验证空密码登录验证
        测试步骤:
            1. 访问登录页面
            2. 输入有效用户名和空密码
            3. 提交登录表单
            4. 验证表单验证
        预期结果:
            - 表单验证阻止提交
            - 浏览器显示必填项提示
        """
        print("\n测试用例 INT-005: 测试空密码登录")
        
        # 准备登录数据
        login_data = self.test_data['empty_password']
        
        # 发送登录请求
        response = self.session.post(
            f"{self.base_url}/login",
            data=login_data,
            allow_redirects=True
        )
        
        # 验证登录结果
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        assert "用户登录" in response.text, "未停留在登录页面"
        
        # 检查是否有前端验证提示
        assert 'required' in response.text, "密码输入框缺少必填验证"
        
        print("✓ 空密码登录验证有效")
    
    def test_login_logout_flow(self):
        """测试完整的登录退出流程"""
        """
        测试用例ID: INT-006
        测试目的: 验证登录退出流程的完整性
        测试步骤:
            1. 有效用户登录
            2. 验证登录成功
            3. 点击退出登录
            4. 验证退出成功
        预期结果:
            - 登录成功
            - 退出成功
            - 重定向到登录页面
            - 无法访问需要登录的页面
        """
        print("\n测试用例 INT-006: 测试完整的登录退出流程")
        
        # 登录
        login_data = self.test_data['valid_user']
        self.session.post(f"{self.base_url}/login", data=login_data)
        
        # 验证登录状态
        response = self.session.get(f"{self.base_url}/")
        assert "欢迎" in response.text, "登录状态验证失败"
        
        # 退出登录
        logout_response = self.session.get(f"{self.base_url}/logout", allow_redirects=True)
        
        # 验证退出结果
        assert logout_response.status_code == 200, f"预期状态码200，实际得到{logout_response.status_code}"
        assert "用户登录" in logout_response.text, "退出后未重定向到登录页面"
        
        # 验证无法访问需要登录的页面
        protected_response = self.session.get(f"{self.base_url}/")
        assert "用户登录" in protected_response.text, "退出后仍能访问受保护页面"
        
        print("✓ 登录退出流程完整有效")
    
    def test_session_persistence(self):
        """测试会话持久性"""
        """
        测试用例ID: INT-007
        测试目的: 验证会话在多个请求间的持久性
        测试步骤:
            1. 有效用户登录
            2. 发送多个请求
            3. 验证会话保持
        预期结果:
            - 登录状态在多个请求间保持
            - 会话信息正确
        """
        print("\n测试用例 INT-007: 测试会话持久性")
        
        # 登录
        login_data = self.test_data['valid_user']
        self.session.post(f"{self.base_url}/login", data=login_data)
        
        # 发送多个请求验证会话
        for i in range(3):
            response = self.session.get(f"{self.base_url}/")
            assert response.status_code == 200, f"第{i+1}次请求失败"
            assert login_data['username'] in response.text, f"第{i+1}次请求会话丢失"
        
        print("✓ 会话在多个请求间保持有效")
    
    def test_concurrent_login(self):
        """测试并发登录"""
        """
        测试用例ID: INT-008
        测试目的: 验证同一用户的并发登录
        测试步骤:
            1. 使用不同会话同时登录同一用户
            2. 验证登录状态
            3. 验证会话隔离
        预期结果:
            - 两个会话都能成功登录
            - 会话相互隔离
            - 一个会话退出不影响另一个
        """
        print("\n测试用例 INT-008: 测试并发登录")
        
        # 创建两个不同的会话
        session1 = requests.Session()
        session2 = requests.Session()
        
        login_data = self.test_data['valid_user']
        
        # 会话1登录
        session1.post(f"{self.base_url}/login", data=login_data)
        response1 = session1.get(f"{self.base_url}/")
        assert login_data['username'] in response1.text, "会话1登录失败"
        
        # 会话2登录同一用户
        session2.post(f"{self.base_url}/login", data=login_data)
        response2 = session2.get(f"{self.base_url}/")
        assert login_data['username'] in response2.text, "会话2登录失败"
        
        # 会话1退出
        session1.get(f"{self.base_url}/logout")
        response1_after_logout = session1.get(f"{self.base_url}/")
        assert "用户登录" in response1_after_logout.text, "会话1退出失败"
        
        # 验证会话2不受影响
        response2_after_logout = session2.get(f"{self.base_url}/")
        assert login_data['username'] in response2_after_logout.text, "会话2受其他会话退出影响"
        
        # 清理
        session1.close()
        session2.close()
        
        print("✓ 并发登录测试通过，会话隔离有效")
    
    def test_login_api_integration(self):
        """测试登录API集成"""
        """
        测试用例ID: INT-009
        测试目的: 验证登录API与前端的集成
        测试步骤:
            1. 直接调用登录API
            2. 验证API响应
            3. 验证会话状态
        预期结果:
            - API返回正确的状态码
            - 返回正确的JSON数据
            - 会话状态正确更新
        """
        print("\n测试用例 INT-009: 测试登录API集成")
        
        # 清理之前的会话
        self.session.get(f"{self.base_url}/logout")
        
        login_data = self.test_data['valid_user']
        
        # 直接调用登录API
        response = self.session.post(
            f"{self.base_url}/login",
            data=login_data,
            headers={'Accept': 'application/json'}
        )
        
        # 验证API响应
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        
        # 验证会话状态
        index_response = self.session.get(f"{self.base_url}/")
        assert "欢迎" in index_response.text, "API登录后会话状态未更新"
        
        print("✓ 登录API集成测试通过")
    
    def test_error_handling_integration(self):
        """测试错误处理集成"""
        """
        测试用例ID: INT-010
        测试目的: 验证错误处理机制的完整性
        测试步骤:
            1. 模拟各种错误情况
            2. 验证错误处理
            3. 验证系统稳定性
        预期结果:
            - 错误得到正确处理
            - 返回友好的错误信息
            - 系统不会崩溃
        """
        print("\n测试用例 INT-010: 测试错误处理集成")
        
        # 测试特殊字符
        special_char_data = {'username': '<script>alert(1)</script>', 'password': 'test123'}
        response = self.session.post(f"{self.base_url}/login", data=special_char_data)
        assert response.status_code == 200, "特殊字符处理失败"
        
        # 测试超长输入
        long_username = 'a' * 1000
        long_data = {'username': long_username, 'password': 'test123'}
        response = self.session.post(f"{self.base_url}/login", data=long_data)
        assert response.status_code == 200, "超长输入处理失败"
        
        # 测试SQL注入
        sql_inject_data = {'username': "' OR 1=1 --", 'password': 'any'}
        response = self.session.post(f"{self.base_url}/login", data=sql_inject_data)
        assert "用户登录" in response.text, "SQL注入防护失败"
        
        print("✓ 错误处理集成测试通过，系统稳定性良好")

if __name__ == "__main__":
    pytest.main(["-v", __file__])