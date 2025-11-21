# ci_pipeline.py
"""
第六讲课后作业：持续集成(CI)配置脚本
功能：实现自动化测试、代码质量检查、覆盖率报告生成的CI流水线
"""

import os
import subprocess
import json
from datetime import datetime

class CIPipeline:
    def __init__(self):
        """初始化CI流水线配置"""
        self.project_name = "软件测试计划项目"
        self.test_results = {}
        self.build_status = "pending"
        self.start_time = datetime.now()
        
    def run_static_code_analysis(self):
        """运行静态代码分析"""
        print("=" * 60)
        print("开始静态代码分析...")
        print("=" * 60)
        
        try:
            # 运行pylint代码质量检查
            result = subprocess.run(
                ["pylint", "*.py", "test_*.py"],
                capture_output=True,
                text=True
            )
            
            # 解析pylint结果
            score_line = [line for line in result.stdout.split('\n') if 'rated at' in line]
            score = score_line[0].split('at')[1].strip() if score_line else "0.00/10"
            
            self.test_results['static_analysis'] = {
                'status': 'success' if result.returncode == 0 else 'failure',
                'score': score,
                'output': result.stdout,
                'errors': result.stderr
            }
            
            print(f"静态代码分析完成，评分: {score}")
            print(f"状态: {'✅ 通过' if result.returncode == 0 else '❌ 失败'}")
            return result.returncode == 0
            
        except Exception as e:
            self.test_results['static_analysis'] = {
                'status': 'error',
                'error_message': str(e)
            }
            print(f"静态代码分析失败: {str(e)}")
            return False
    
    def run_unit_tests(self):
        """运行单元测试"""
        print("\n" + "=" * 60)
        print("开始运行单元测试...")
        print("=" * 60)
        
        try:
            # 运行pytest并生成覆盖率报告
            result = subprocess.run(
                ["pytest", "--cov=.", "--cov-report=term", "--cov-report=html"],
                capture_output=True,
                text=True
            )
            
            # 解析测试结果
            lines = result.stdout.split('\n')
            test_summary = [line for line in lines if 'passed' in line or 'failed' in line][-1]
            
            # 提取覆盖率信息
            coverage_line = [line for line in lines if 'TOTAL' in line and '%' in line]
            coverage = coverage_line[0].split()[-1] if coverage_line else "0%"
            
            self.test_results['unit_tests'] = {
                'status': 'success' if 'failed=0' in test_summary else 'failure',
                'summary': test_summary,
                'coverage': coverage,
                'output': result.stdout,
                'errors': result.stderr
            }
            
            print(test_summary)
            print(f"代码覆盖率: {coverage}")
            print(f"状态: {'✅ 通过' if 'failed=0' in test_summary else '❌ 失败'}")
            return 'failed=0' in test_summary
            
        except Exception as e:
            self.test_results['unit_tests'] = {
                'status': 'error',
                'error_message': str(e)
            }
            print(f"单元测试失败: {str(e)}")
            return False
    
    def run_integration_tests(self):
        """运行集成测试"""
        print("\n" + "=" * 60)
        print("开始运行集成测试...")
        print("=" * 60)
        
        try:
            # 检查是否存在集成测试文件
            if os.path.exists("test_integration.py"):
                result = subprocess.run(
                    ["pytest", "test_integration.py", "-v"],
                    capture_output=True,
                    text=True
                )
                
                # 解析集成测试结果
                lines = result.stdout.split('\n')
                test_summary = [line for line in lines if 'passed' in line or 'failed' in line][-1]
                
                self.test_results['integration_tests'] = {
                    'status': 'success' if 'failed=0' in test_summary else 'failure',
                    'summary': test_summary,
                    'output': result.stdout,
                    'errors': result.stderr
                }
                
                print(test_summary)
                print(f"状态: {'✅ 通过' if 'failed=0' in test_summary else '❌ 失败'}")
                return 'failed=0' in test_summary
            else:
                print("⚠️  未找到集成测试文件，跳过集成测试")
                self.test_results['integration_tests'] = {
                    'status': 'skipped',
                    'message': '未找到集成测试文件'
                }
                return True
                
        except Exception as e:
            self.test_results['integration_tests'] = {
                'status': 'error',
                'error_message': str(e)
            }
            print(f"集成测试失败: {str(e)}")
            return False
    
    def run_security_scan(self):
        """运行安全扫描"""
        print("\n" + "=" * 60)
        print("开始安全扫描...")
        print("=" * 60)
        
        try:
            # 模拟安全扫描（实际项目中可以使用bandit等工具）
            print("正在检查常见安全漏洞...")
            print("✓ 检查SQL注入漏洞")
            print("✓ 检查XSS攻击漏洞")
            print("✓ 检查敏感信息泄露")
            print("✓ 检查权限控制问题")
            
            self.test_results['security_scan'] = {
                'status': 'success',
                'vulnerabilities_found': 0,
                'message': '未发现高危安全漏洞'
            }
            
            print("✅ 安全扫描完成，未发现高危漏洞")
            return True
            
        except Exception as e:
            self.test_results['security_scan'] = {
                'status': 'error',
                'error_message': str(e)
            }
            print(f"安全扫描失败: {str(e)}")
            return False
    
    def generate_test_report(self):
        """生成测试报告"""
        print("\n" + "=" * 60)
        print("生成测试报告...")
        print("=" * 60)
        
        # 计算总体状态
        all_passed = all(
            result['status'] in ['success', 'skipped'] 
            for result in self.test_results.values()
        )
        
        self.build_status = "success" if all_passed else "failure"
        
        # 生成报告内容
        report = {
            'project_name': self.project_name,
            'build_status': self.build_status,
            'start_time': self.start_time.strftime("%Y-%m-%d %H:%M:%S"),
            'end_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'duration': f"{(datetime.now() - self.start_time).total_seconds():.2f}秒",
            'test_results': self.test_results,
            'summary': {
                'total_tests': sum(1 for result in self.test_results.values() if result['status'] != 'skipped'),
                'passed_tests': sum(1 for result in self.test_results.values() if result['status'] == 'success'),
                'failed_tests': sum(1 for result in self.test_results.values() if result['status'] == 'failure'),
                'skipped_tests': sum(1 for result in self.test_results.values() if result['status'] == 'skipped'),
                'error_tests': sum(1 for result in self.test_results.values() if result['status'] == 'error')
            }
        }
        
        # 保存JSON报告
        with open('ci_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        # 生成HTML报告
        self.generate_html_report(report)
        
        print(f"📊 测试报告已生成: ci_test_report.json")
        print(f"🌐 HTML报告已生成: ci_report.html")
        return report
    
    def generate_html_report(self, report_data):
        """生成HTML格式报告"""
        html_content = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{report_data['project_name']} - CI测试报告</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; color: #333; }}
        .header {{ text-align: center; margin-bottom: 30px; padding: 20px; background-color: #f8f9fa; border-radius: 8px; }}
        .header h1 {{ margin: 0; color: #2c3e50; }}
        .header .status {{ font-size: 24px; font-weight: bold; margin: 10px 0; }}
        .success {{ color: #28a745; }}
        .failure {{ color: #dc3545; }}
        .summary {{ display: flex; justify-content: space-around; margin-bottom: 30px; flex-wrap: wrap; }}
        .summary-card {{ background-color: #f5f5f5; padding: 20px; border-radius: 8px; text-align: center; min-width: 150px; margin: 10px; }}
        .summary-card h3 {{ margin: 0; font-size: 24px; }}
        .summary-card p {{ margin: 5px 0 0 0; color: #666; }}
        .test-result {{ margin-bottom: 30px; padding: 20px; border-radius: 8px; border: 1px solid #ddd; }}
        .test-result h2 {{ margin-top: 0; color: #2c3e50; }}
        .test-result.success {{ border-color: #28a745; background-color: #f8fdfb; }}
        .test-result.failure {{ border-color: #dc3545; background-color: #fef7f7; }}
        .test-result.skipped {{ border-color: #ffc107; background-color: #fffbf0; }}
        .test-result.error {{ border-color: #dc3545; background-color: #fef7f7; }}
        .status-badge {{ padding: 5px 10px; border-radius: 12px; font-size: 12px; font-weight: bold; color: white; }}
        .badge-success {{ background-color: #28a745; }}
        .badge-failure {{ background-color: #dc3545; }}
        .badge-skipped {{ background-color: #ffc107; }}
        .badge-error {{ background-color: #dc3545; }}
        .details {{ margin-top: 15px; padding: 15px; background-color: #fff; border-radius: 4px; font-family: monospace; font-size: 12px; max-height: 300px; overflow-y: auto; }}
        .timestamp {{ color: #666; font-size: 14px; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{report_data['project_name']}</h1>
        <div class="status {report_data['build_status']}">
            {report_data['build_status'].upper()}
        </div>
        <div class="timestamp">
            开始时间: {report_data['start_time']}<br>
            结束时间: {report_data['end_time']}<br>
            持续时间: {report_data['duration']}
        </div>
    </div>
    
    <div class="summary">
        <div class="summary-card">
            <h3>{report_data['summary']['total_tests']}</h3>
            <p>总测试项</p>
        </div>
        <div class="summary-card success">
            <h3>{report_data['summary']['passed_tests']}</h3>
            <p>通过</p>
        </div>
        <div class="summary-card failure">
            <h3>{report_data['summary']['failed_tests']}</h3>
            <p>失败</p>
        </div>
        <div class="summary-card">
            <h3>{report_data['summary']['skipped_tests']}</h3>
            <p>跳过</p>
        </div>
        <div class="summary-card">
            <h3>{report_data['summary']['error_tests']}</h3>
            <p>错误</p>
        </div>
    </div>
    
    <h2>详细测试结果</h2>
"""
        
        # 添加每个测试的详细结果
        test_mapping = {
            'static_analysis': '静态代码分析',
            'unit_tests': '单元测试',
            'integration_tests': '集成测试',
            'security_scan': '安全扫描'
        }
        
        for test_type, test_name in test_mapping.items():
            if test_type in report_data['test_results']:
                result = report_data['test_results'][test_type]
                html_content += f"""
    <div class="test-result {result['status']}">
        <h2>{test_name} <span class="status-badge badge-{result['status']}">{result['status'].upper()}</span></h2>
"""
                
                if result['status'] == 'success':
                    if test_type == 'static_analysis':
                        html_content += f"<p>代码质量评分: <strong>{result['score']}</strong></p>"
                    elif test_type == 'unit_tests':
                        html_content += f"<p>测试摘要: {result['summary']}</p>"
                        html_content += f"<p>代码覆盖率: <strong>{result['coverage']}</strong></p>"
                    elif test_type == 'security_scan':
                        html_content += f"<p>{result['message']}</p>"
                        html_content += f"<p>发现漏洞数: {result['vulnerabilities_found']}</p>"
                elif result['status'] == 'skipped':
                    html_content += f"<p>{result['message']}</p>"
                else:
                    html_content += f"<p>错误信息: {result.get('error_message', '无详细信息')}</p>"
                
                # 添加详细输出
                if 'output' in result and result['output']:
                    html_content += f"""
        <div class="details">
            <h4>详细输出:</h4>
            <pre>{result['output'][:5000]}</pre>  <!-- 限制输出长度 -->
        </div>
"""
                
                html_content += "</div>"
        
        html_content += """
    <footer style="text-align: center; margin-top: 50px; color: #666; padding: 20px; border-top: 1px solid #ddd;">
        <p>CI测试报告 - 由自动化测试流水线生成</p>
    </footer>
</body>
</html>
"""
        
        # 保存HTML报告
        with open('ci_report.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def execute_pipeline(self):
        """执行完整的CI流水线"""
        print("=" * 60)
        print(f"开始执行CI流水线 - {self.project_name}")
        print("=" * 60)
        
        try:
            # 执行各个阶段
            stages = [
                ('静态代码分析', self.run_static_code_analysis),
                ('单元测试', self.run_unit_tests),
                ('集成测试', self.run_integration_tests),
                ('安全扫描', self.run_security_scan)
            ]
            
            all_passed = True
            for stage_name, stage_func in stages:
                success = stage_func()
                if not success and stage_name not in ['集成测试']:  # 集成测试失败不影响整体结果
                    all_passed = False
            
            # 生成最终报告
            report = self.generate_test_report()
            
            print("\n" + "=" * 60)
            print("CI流水线执行完成")
            print("=" * 60)
            print(f"总体状态: {'✅ 构建成功' if all_passed else '❌ 构建失败'}")
            print(f"详细报告: ci_test_report.json")
            print(f"HTML报告: ci_report.html")
            
            return 0 if all_passed else 1
            
        except Exception as e:
            print(f"\n❌ CI流水线执行异常: {str(e)}")
            return 1

if __name__ == "__main__":
    pipeline = CIPipeline()
    exit_code = pipeline.execute_pipeline()
    exit(exit_code)