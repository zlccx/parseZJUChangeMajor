from zdbk import ZDBKBrowser, ZDBKLogin, ZDBKData, ZDBKExcel, Colors
from zdbk.utils import load_cookies
import time

def main():
    """
    主函数 - 使用cookie优化的流程
    1. 尝试加载已保存的cookie
    2. 如果cookie存在，尝试直接使用cookie获取数据
    3. 如果cookie不存在或无效，使用selenium模拟登录并保存cookie
    """
    print("start...")
    
    # 尝试加载已保存的cookie
    cookies = load_cookies()
    browser = None
    driver = None
    
    if cookies:
        print(Colors.green("已加载保存的cookie，尝试直接获取数据..."))
        
        # 创建数据处理实例，使用cookie直接获取数据
        data_handler = ZDBKData(cookies=cookies)
        
        try:
            # 尝试获取所有专业数据
            major_data = data_handler.get_all_majors(year="2025")
            
            if major_data:
                print(Colors.green("使用cookie直接获取数据成功！"))
                
                # 保存数据为JSON文件
                data_handler.save_major_data(major_data)
                
                # 打印数据表格
                data_handler.print_major_data(major_data)
                
                # 生成Excel文件
                print("\n正在生成Excel文件...")
                excel_handler = ZDBKExcel()
                if excel_handler.json_to_excel(major_data):
                    print(Colors.green("Excel文件生成成功！"))
                else:
                    print(Colors.red("Excel文件生成失败！"))
                
                return  # 成功获取数据，直接返回
            else:
                print(Colors.yellow("使用cookie获取数据失败，将使用selenium登录..."))
        except Exception as e:
            print(Colors.yellow(f"使用cookie获取数据时出错: {e}，将使用selenium登录..."))
    else:
        print(Colors.yellow("未找到保存的cookie，将使用selenium登录..."))
    
    # cookie不存在或无效，使用selenium登录
    browser = ZDBKBrowser()
    driver = browser.launch()
    
    if driver:
        # 创建登录实例并检查登录状态
        login = ZDBKLogin(driver)
        if login.check_login_status():
            print(Colors.green("网站访问成功！已自动登录。"))
            
            try:
                # 获取登录后的cookie
                cookies = driver.get_cookies()
                
                # 创建数据处理实例，使用登录后的cookie获取数据
                data_handler = ZDBKData(driver=driver, cookies=cookies)
                
                # 获取所有专业数据
                major_data = data_handler.get_all_majors(year="2025")
                
                if major_data:
                    # 保存数据为JSON文件
                    data_handler.save_major_data(major_data)
                    
                    # 打印数据表格
                    data_handler.print_major_data(major_data)
                    
                    # 生成Excel文件
                    print("\n正在生成Excel文件...")
                    excel_handler = ZDBKExcel()
                    if excel_handler.json_to_excel(major_data):
                        print(Colors.green("Excel文件生成成功！"))
                    else:
                        print(Colors.red("Excel文件生成失败！"))
                else:
                    print(Colors.red("未获取到任何专业数据"))
                    
            except Exception as e:
                print(Colors.red(f"数据处理过程中出现错误: {e}"))
                import traceback
                traceback.print_exc()
        
        # 直接关闭浏览器
        browser.close()
    else:
        print(Colors.red("网站访问或登录失败，请检查网络连接、浏览器配置或登录信息。"))

if __name__ == "__main__":
    # 使用cookie优化方式
    main()