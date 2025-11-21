# file: test_browser.py
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import os


def test_login_page():
    # 配置 Edge 选项
    edge_options = Options()
    # edge_options.add_argument('--headless')  # 如需无头模式可取消注释
    
    # 手动指定驱动路径
    driver_path = r"D:\edgedriver_win32\msedgedriver.exe"
    service = Service(executable_path=driver_path)
    driver = webdriver.Edge(service=service, options=edge_options)
    
    try:
        driver.get("http://127.0.0.1:5000/login")
        assert "登录" in driver.page_source
    finally:
        driver.quit()