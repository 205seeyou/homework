# web_login_test.py - 使用Selenium进行Web登录功能测试

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import json
from datetime import datetime

class WebLoginTest:
    def __init__(self):
        """初始化测试环境"""
        # 配置Chrome选项
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-infobars")
        
        # 初始化WebDriver
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)
        self.base_url = "http://127.0.0.1:5000"
        
        # 测试数据
        self.test_data = {
            'valid_user': {'username': 'admin', 'password': 'admin123'},
            'invalid_user': {'username': 'invalid', 'password': 'invalid'},
            'empty_fields': {'username': '', 'password': ''},
            'wrong_password': {'username': 'admin', 'password': 'wrongpassword'}
        }
        
        # 测试结果
        self.test_results = []
    
    def navigate_to_login(self):
        """导航到登录页面"""
        self.driver.get(f"{self.base_url}/login")
        return self.wait.until(EC.title_contains("用户登录"))
    
    def enter_credentials(self, username, password):
        """输入用户名和密码"""
        username_field = self.wait.until(EC.presence_of_element_located((By.NAME, "username")))
        password_field = self.driver.find_element(By.NAME, "password")
        
        username_field.clear()
        username_field.send_keys(username)
        
        password_field.clear()
        password_field.send_keys(password)
    
    def click_login_button(self):
        """点击登录按钮"""
        login_button = self.driver.find_element(By.TAG_NAME, "button")
        login_button.click()
    
    def login(self, username, password):
        """完整的登录流程"""
        self.navigate_to_login()
        self.enter_credentials(username, password)
        self.click_login_button()
        time.sleep(1)  # 等待页面加载
    
    def is_login_successful(self):
        """判断登录是否成功"""
        return "欢迎" in self.driver.page_source and "退出登录" in self.driver.page_source
    
    def is_error_message_displayed(self):
        """判断错误信息是否显示"""
        try:
            error_element = self.driver.find_element(By.XPATH, "//div[@style='color: red;']")
            return error_element.is_displayed()
        except:
            return False
    
    def get_error_message(self):
        """获取错误信息文本"""
        try:
            error_element = self.driver.find_element(By.XPATH, "//div[@style='color: red;']")
            return error_element.text
        except:
            return ""
    
    def logout(self):
        """退出登录"""
        try:
            logout_link = self.driver.find_element(By.LINK_TEXT, "退出登录")
            logout_link.click()
            time.sleep(1)
        except:
            pass
    
    def run_test_case(self, test_case_name, username, password, expected_result, expected_error=None):
        """运行单个测试用例"""
        test_result = {
            'test_case': test_case_name,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'username': username,
            'password': '******',  # 密码脱敏
            'expected_result': expected_result,
            'actual_result': None,
            'error_message': None,
            'status': 'FAIL'
        }
        
        try:
            print(f"\n{'='*60}")
            print(f"测试用例: {test_case_name}")
            print(f"用户名: {username}, 密码: {'******'}")
            print(f"预期结果: {expected_result}")
            
            # 执行登录
            self.login(username, password)
            
            # 验证结果
            if expected_result == "success":
                actual_result = self.is_login_successful()
                test_result['actual_result'] = "登录成功" if actual_result else "登录失败"
                
                if actual_result:
                    test_result['status'] = 'PASS'
                    print("✓ 测试通过: 登录成功")
                    self.logout()
                else:
                    test_result['status'] = 'FAIL'
                    print("✗ 测试失败: 登录未成功")
            
            elif expected_result == "error":
                actual_result = self.is_error_message_displayed()
                error_message = self.get_error_message()
                
                test_result['actual_result'] = "显示错误信息" if actual_result else "未显示错误信息"
                test_result['error_message'] = error_message
                
                if actual_result and (expected_error is None or expected_error in error_message):
                    test_result['status'] = 'PASS'
                    print(f"✓ 测试通过: {error_message}")
                else:
                    test_result['status'] = 'FAIL'
                    print(f"✗ 测试失败: 错误信息不匹配或未显示")
            
            self.test_results.append(test_result)
            
        except Exception as e:
            test_result['status'] = 'ERROR'
            test_result['error_message'] = str(e)
            self.test_results.append(test_result)
            print(f"✗ 测试异常: {str(e)}")
        
        return test_result
    
    def run_all_tests(self):
        """运行所有测试用例"""
        print("开始执行Web登录功能测试...")
        print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"测试地址: {self.base_url}")
        
        # 测试用例列表
        test_cases = [
            {
                'name': '测试有效用户登录',
                'username': self.test_data['valid_user']['username'],
                'password': self.test_data['valid_user']['password'],
                'expected': 'success'
            },
            {
                'name': '测试无效用户登录',
                'username': self.test_data['invalid_user']['username'],
                'password': self.test_data['invalid_user']['password'],
                'expected': 'error',
                'expected_error': '用户名或密码错误'
            },
            {
                'name': '测试空用户名登录',
                'username': self.test_data['empty_fields']['username'],
                'password': self.test_data['valid_user']['password'],
                'expected': 'error'
            },
            {
                'name': '测试空密码登录',
                'username': self.test_data['valid_user']['username'],
                'password': self.test_data['empty_fields']['password'],
                'expected': 'error'
            },
            {
                'name': '测试错误密码登录',
                'username': self.test_data['valid_user']['username'],
                'password': self.test_data['wrong_password']['password'],
                'expected': 'error',
                'expected_error': '用户名或密码错误'
            },
            {
                'name': '测试特殊字符用户名',
                'username': 'user@test.com',
                'password': 'password',
                'expected': 'error',
                'expected_error': '用户名或密码错误'
            },
            {
                'name': '测试超长用户名',
                'username': 'a' * 50,
                'password': 'password',
                'expected': 'error',
                'expected_error': '用户名或密码错误'
            }
        ]
        
        # 执行所有测试用例
        for test_case in test_cases:
            self.run_test_case(
                test_case['name'],
                test_case['username'],
                test_case['password'],
                test_case['expected'],
                test_case.get('expected_error')
            )
        
        # 生成测试报告
        self.generate_test_report()
        
        # 输出测试总结
        self.print_test_summary()
        
        return self.test_results
    
    def print_test_summary(self):
        """打印测试总结"""
        total = len(self.test_results)
        passed = len([r for r in self.test_results if r['status'] == 'PASS'])
        failed = len([r for r in self.test_results if r['status'] == 'FAIL'])
        errors = len([r for r in self.test_results if r['status'] == 'ERROR'])
        
        print(f"\n{'='*60}")
        print("测试总结")
        print(f"{'='*60}")
        print(f"总测试用例数: {total}")
        print(f"通过: {passed}")
        print(f"失败: {failed}")
        print(f"错误: {errors}")
        print(f"通过率: {passed/total*100:.1f}%" if total > 0 else "无测试用例")
        
        # 显示失败的测试用例
        if failed > 0:
            print(f"\n失败的测试用例:")
            for result in self.test_results:
                if result['status'] == 'FAIL':
                    print(f"- {result['test_case']}")
                    if result['error_message']:
                        print(f"  错误信息: {result['error_message']}")
    
    def generate_test_report(self):
        """生成测试报告"""
        # 保存测试结果到JSON文件
        with open('test_results.json', 'w', encoding='utf-8') as f:
            json.dump(self.test_results, f, ensure_ascii=False, indent=2)
        
        # 生成HTML报告
        html_report = self.generate_html_report()
        with open('test_report.html', 'w', encoding='utf-8') as f:
            f.write(html_report)
        
        print(f"\n测试报告已生成:")
        print(f"- JSON格式: test_results.json")
        print(f"- HTML格式: test_report.html")
    
    def generate_html_report(self):
        """生成HTML测试报告"""
        total = len(self.test_results)
        passed = len([r for r in self.test_results if r['status'] == 'PASS'])
        failed = len([r for r in self.test_results if r['status'] == 'FAIL'])
        errors = len([r for r in self.test_results if r['status'] == 'ERROR'])
        
        # 生成测试结果表格
        results_table = ""
        for i, result in enumerate(self.test_results, 1):
            status_class = {
                'PASS': 'success',
                'FAIL': 'danger',
                'ERROR': 'warning'
            }[result['status']]
            
            status_text = {
                'PASS': '通过',
                'FAIL': '失败',
                'ERROR': '错误'
            }[result['status']]
            
            results_table += f"""
            <tr>
                <td>{i}</td>
                <td>{result['test_case']}</td>
                <td>{result['username']}</td>
                <td>{result['expected_result']}</td>
                <td>{result['actual_result']}</td>
                <td><span class="badge bg-{status_class}">{status_text}</span></td>
                <td>{result['timestamp']}</td>
            </tr>
            """
        
        html_template = f"""
        <!DOCTYPE html>
        <html lang="zh-CN">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Web登录功能测试报告</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
        </head>
        <body>
            <div class="container mt-5">
                <h1 class="text-center mb-4">Web登录功能测试报告</h1>
                
                <div class="card mb-4">
                    <div class="card-header bg-primary text-white">
                        <h2 class="h4 mb-0">测试概览</h2>
                    </div>
                    <div class="card-body">
                        <div class="row">
                            <div class="col-md-3 text-center">
                                <div class="card bg-light p-3">
                                    <h3 class="h5">总用例数</h3>
                                    <p class="display-4">{total}</p>
                                </div>
                            </div>
                            <div class="col-md-3 text-center">
                                <div class="card bg-success text-white p-3">
                                    <h3 class="h5">通过</h3>
                                    <p class="display-4">{passed}</p>
                                </div>
                            </div>
                            <div class="col-md-3 text-center">
                                <div class="card bg-danger text-white p-3">
                                    <h3 class="h5">失败</h3>
                                    <p class="display-4">{failed}</p>
                                </div>
                            </div>
                            <div class="col-md-3 text-center">
                                <div class="card bg-warning text-white p-3">
                                    <h3 class="h5">错误</h3>
                                    <p class="display-4">{errors}</p>
                                </div>
                            </div>
                        </div>
                        <div class="mt-3">
                            <h4>通过率: {passed/total*100:.1f}%</h4>
                            <h4>测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</h4>
                            <h4>测试地址: {self.base_url}</h4>
                        </div>
                    </div>
                </div>
                
                <div class="card">
                    <div class="card-header bg-secondary text-white">
                        <h2 class="h4 mb-0">详细测试结果</h2>
                    </div>
                    <div class="card-body">
                        <div class="table-responsive">
                            <table class="table table-striped table-hover">
                                <thead class="table-dark">
                                    <tr>
                                        <th>序号</th>
                                        <th>测试用例</th>
                                        <th>用户名</th>
                                        <th>预期结果</th>
                                        <th>实际结果</th>
                                        <th>状态</th>
                                        <th>测试时间</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {results_table}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
            
            <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
        </body>
        </html>
        """
        
        return html_template
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()

if __name__ == "__main__":
    # 运行测试
    test = WebLoginTest()
    try:
        results = test.run_all_tests()
    finally:
        test.close()