from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
from typing import Optional

from .colors import Colors

class ZDBKBrowser:
    """浙江大学本科教务网浏览器管理类"""
    
    def __init__(self):
        """初始化浏览器管理类"""
        self.driver = None
        self.is_initialized = False
    
    def launch(self, url: str = "https://zdbk.zju.edu.cn") -> Optional[webdriver.Chrome]:
        """启动浏览器并打开指定网站"""
        # 配置Chrome选项
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # 无头模式
        chrome_options.add_argument("--disable-gpu")  # 禁用GPU加速
        chrome_options.add_argument("--no-sandbox")  # 禁用沙箱
        chrome_options.add_argument("--disable-dev-shm-usage")  # 禁用/dev/shm使用
        chrome_options.add_argument("--disable-extensions")  # 禁用扩展
        chrome_options.add_argument("--disable-popup-blocking")  # 禁用弹窗阻止
        chrome_options.add_argument("--window-size=1920,1080")  # 设置窗口大小
        
        try:
            # 创建Chrome浏览器实例
            self.driver = webdriver.Chrome(options=chrome_options)
            self.is_initialized = True
            
            # 打开浙江大学本科教务网
            print(f"正在打开网站: {url}")
            self.driver.get(url)
            
            # 等待页面加载
            time.sleep(3)
            
            # 获取页面标题
            page_title = self.driver.title
            print(f"页面标题: {page_title}")
            
            # 获取当前URL
            current_url = self.driver.current_url
            print(f"当前URL: {current_url}")
            
            return self.driver
            
        except Exception as e:
            print(Colors.red(f"打开网站时出现错误: {e}"))
            return None
    
    def get_driver(self) -> Optional[webdriver.Chrome]:
        """获取当前浏览器驱动实例"""
        return self.driver
    
    def is_ready(self) -> bool:
        """检查浏览器是否准备就绪"""
        return self.is_initialized and self.driver is not None
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()
            self.driver = None
            self.is_initialized = False
            print("浏览器已关闭。")
    
    def __enter__(self):
        """上下文管理器入口"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close()
