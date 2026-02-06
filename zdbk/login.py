from selenium.webdriver.common.by import By
import time
from typing import Optional

from .colors import Colors
from .utils import load_config, save_cookies

class ZDBKLogin:
    """浙江大学本科教务网登录认证类"""
    
    def __init__(self, driver):
        """初始化登录认证类"""
        self.driver = driver
        self.is_logged_in = False
        
        # 登录相关URL模式
        self.login_url_pattern = "https://zdbk.zju.edu.cn/jwglxt/xtgl/login_slogin.html"
        self.zjuam_url_pattern = "https://zjuam.zju.edu.cn/cas/login"
    
    def perform_zju_login(self) -> bool:
        """在浙江大学统一身份认证页面执行登录"""
        username, password = load_config()
        
        if not username or not password:
            print(Colors.red("无法获取用户名或密码，请检查config.json文件"))
            return False
        
        print(f"用户名: {Colors.blue(username)}")
        print(f"密码: {Colors.blue('*' * len(password))}")
        
        try:
            # 等待页面加载完成
            time.sleep(3)
            
            # 输入用户名
            username_input = self.driver.find_element(By.XPATH, "/html/body/div/div[3]/div[2]/div/div[2]/div/div[1]/form/div[1]/div/input[1]")
            username_input.clear()
            username_input.send_keys(username)
            print(Colors.green("用户名输入成功"))
            
            # 输入密码
            password_input = self.driver.find_element(By.XPATH, "/html/body/div/div[3]/div[2]/div/div[2]/div/div[1]/form/div[2]/div/input")
            password_input.clear()
            password_input.send_keys(password)
            print(Colors.green("密码输入成功"))
            
            # 点击登录按钮
            login_button = self.driver.find_element(By.XPATH, "/html/body/div/div[3]/div[2]/div/div[2]/div/div[1]/form/div[4]/div[1]/button")
            login_button.click()
            print(Colors.blue("已点击登录按钮"))
            
            # 等待登录完成
            time.sleep(5)
            
            # 保存cookie到文件
            cookies = self.driver.get_cookies()
            if save_cookies(cookies):
                print(Colors.green("登录成功，cookie已保存到文件"))
            else:
                print(Colors.yellow("登录成功，但保存cookie失败"))
            
            self.is_logged_in = True
            return True
            
        except Exception as e:
            print(Colors.red(f"登录过程中出现错误: {e}"))
            return False
    
    def check_login_status(self) -> bool:
        """检查登录状态"""
        current_url = self.driver.current_url
        
        if self.login_url_pattern in current_url:
            print(Colors.yellow("需要登录"))
            
            # 点击登录元素跳转到统一身份认证页面
            try:
                login_element = self.driver.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[2]/div[1]/form/div[1]/div/img")
                login_element.click()
                print(Colors.blue("已点击登录元素，跳转到统一身份认证页面"))
                time.sleep(3)  # 等待页面跳转
                
                # 检查是否跳转到了统一身份认证页面
                if self.zjuam_url_pattern in self.driver.current_url:
                    print(Colors.yellow("已跳转到统一身份认证页面，开始执行登录"))
                    return self.perform_zju_login()
                else:
                    print(Colors.red("未能成功跳转到统一身份认证页面"))
                    return False
                    
            except Exception as e:
                print(Colors.red(f"点击登录元素时出现错误: {e}"))
                return False
            
        elif self.zjuam_url_pattern in current_url:
            print(Colors.yellow("需要登录 - 检测到统一身份认证页面"))
            return self.perform_zju_login()
        
        else:
            print(Colors.green("登录成功"))
            self.is_logged_in = True
            return True
    
    def get_login_status(self) -> bool:
        """获取当前登录状态"""
        return self.is_logged_in
    
    def set_driver(self, driver):
        """设置浏览器驱动"""
        self.driver = driver
