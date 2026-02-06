import json
import time
import requests
from typing import Dict, List, Optional

from .colors import Colors
from .utils import format_params, cookies_to_dict

class ZDBKData:
    """浙江大学本科教务网数据获取与处理类"""
    
    def __init__(self, driver=None, cookies=None):
        """初始化数据处理类"""
        self.driver = driver
        self.cookies = cookies
        self.session = requests.Session()
        
        # 加载配置文件获取学号
        from .utils import load_config
        self.username, _ = load_config()
        
        # 如果提供了cookies，设置到session中
        if cookies:
            cookie_dict = cookies_to_dict(cookies) if isinstance(cookies, list) else cookies
            self.session.cookies.update(cookie_dict)
    
    def get_colleges(self) -> Dict[str, str]:
        """获取所有学院的代码和名称"""
        colleges = {
            "41": "文学院",
            "42": "历史学院",
            "43": "哲学学院",
            "38": "外国语学院",
            "25": "传媒与国际文化学院",
            "56": "艺术与考古学院",
            "01": "经济学院",
            "A0": "光华法学院",
            "03": "教育学院",
            "20": "管理学院",
            "24": "公共管理学院",
            "48": "公共体育与艺术部",
            "55": "马克思主义学院",
            "82": "数学科学学院",
            "32": "物理学院",
            "77": "化学系",
            "83": "地球科学学院",
            "79": "心理与行为科学系",
            "58": "机械工程学院",
            "80": "材料科学与工程学院",
            "59": "能源工程学院",
            "10": "电气工程学院",
            "12": "建筑工程学院",
            "81": "化学工程与生物工程学院",
            "74": "海洋学院",
            "26": "航空航天学院",
            "65": "高分子科学与工程学系",
            "84": "光电科学与工程学院",
            "85": "信息与电子工程学院",
            "86": "控制科学与工程学院",
            "21": "计算机科学与技术学院",
            "15": "生物医学工程与仪器科学学院",
            "07": "生命科学学院",
            "13": "生物系统工程与食品科学学院",
            "14": "环境与资源学院",
            "16": "农业与生物技术学院",
            "17": "动物科学学院",
            "18": "医学院",
            "19": "药学院",
            "23": "国际教育学院",
            "30": "竺可桢学院"
        }
        return colleges
    
    def get_major_data(self, college_code: str, year: str = "2025", page_size: int = 100, page: int = 1) -> Optional[Dict]:
        """获取指定学院的专业数据"""
        try:
            # API端点
            api_url = f"https://zdbk.zju.edu.cn/jwglxt/xjydnew/zzysqgl_cxZzyksqzyList.html?doType=query&gnmkdm=N3020&su={self.username}"
            
            # 请求参数
            params = {
                "sqxydm": college_code,
                "nj": year,
                "queryModel.showCount": str(page_size),
                "queryModel.currentPage": str(page)
            }
            
            # 请求头 - 模拟浏览器请求
            headers = {
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Referer": f"https://zdbk.zju.edu.cn/jwglxt/xjydnew/zzysqgl_cxZzyksqzyList.html?gnmkdm=N3020&layout=default&su={self.username}",
                "Origin": "https://zdbk.zju.edu.cn",
                "Accept": "application/json, text/javascript, */*; q=0.01",
                "X-Requested-With": "XMLHttpRequest"
            }
            
            # 如果有cookies，直接使用requests发送请求
            if self.cookies:
                try:
                    response = self.session.post(api_url, data=params, headers=headers, timeout=10)
                    response.raise_for_status()
                    response_data = json.loads(response.text)
                    return response_data
                except Exception as e:
                    print(Colors.yellow(f"使用requests获取数据失败，尝试回退到selenium: {e}"))
                    # 如果requests请求失败，回退到使用selenium
                    if not self.driver:
                        print(Colors.red("没有可用的浏览器驱动，无法回退到selenium"))
                        return None
            
            # 没有cookies或者requests请求失败，使用selenium执行JavaScript
            if self.driver:
                js_code = f"""
                var xhr = new XMLHttpRequest();
                xhr.open('POST', '{api_url}', false);
                xhr.setRequestHeader('Content-Type', 'application/x-www-form-urlencoded');
                xhr.send('{format_params(params)}');
                return xhr.responseText;
                """
                
                response_text = self.driver.execute_script(js_code)
                
                # 解析JSON响应
                response_data = json.loads(response_text)
                
                return response_data
            
            return None
            
        except Exception as e:
            print(Colors.red(f"获取专业数据时出现错误: {e}"))
            return None
    
    def get_all_majors(self, year: str = "2025") -> List[Dict[str, any]]:
        """获取所有学院的所有专业数据"""
        colleges = self.get_colleges()
        all_majors = []
        
        print(f"开始获取所有学院的专业数据（年级: {year}）...")
        
        for college_code, college_name in colleges.items():
            print(f"\n正在获取 {Colors.blue(college_name)} 的专业数据...")
            
            # 获取该学院的专业数据
            response_data = self.get_major_data(college_code, year, page_size=100, page=1)
            
            if response_data and "items" in response_data:
                items = response_data["items"]
                print(f"  找到 {Colors.green(len(items))} 个专业")
                
                for item in items:
                    try:
                        # 提取核心信息
                        major_info = {
                            "学院": college_name,
                            "专业名称": item.get("sqzymc", "未知专业"),
                            "余量": int(item.get("yl", 0)),
                            "已申请人数": int(item.get("sqrs", 0))
                        }
                        
                        # 计算报录比
                        if major_info["余量"] == 0:
                            major_info["报录比"] = "无名额"
                        else:
                            major_info["报录比"] = round(major_info["已申请人数"] / major_info["余量"], 2)
                        
                        all_majors.append(major_info)
                        
                    except Exception as e:
                        print(f"  解析专业数据时出现错误: {e}")
                        continue
            else:
                print(f"  {Colors.red('未找到专业数据或请求失败')}")
        
        print(f"\n所有学院数据获取完成，共找到 {Colors.green(len(all_majors))} 个专业")
        return all_majors
    
    def save_major_data(self, major_data: List[Dict[str, any]], filename: str = "major_transfer_data.json") -> bool:
        """将专业数据保存为JSON文件"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(major_data, f, ensure_ascii=False, indent=2)
            print(f"\n{Colors.green('数据保存成功！')} 文件: {filename}")
            return True
        except Exception as e:
            print(f"\n{Colors.red(f'保存数据时出现错误: {e}')}")
            return False
    
    def print_major_data(self, major_data: List[Dict[str, any]]) -> None:
        """以表格形式打印专业数据"""
        if not major_data:
            print(Colors.red("没有专业数据可显示"))
            return
        
        # 计算各列最大宽度
        max_college_len = max(len(item["学院"]) for item in major_data) + 2
        max_major_len = max(len(item["专业名称"]) for item in major_data) + 2
        max_yl_len = max(len(str(item["余量"])) for item in major_data) + 2
        max_sqrs_len = max(len(str(item["已申请人数"])) for item in major_data) + 2
        max_ratio_len = max(len(str(item["报录比"])) for item in major_data) + 2
        
        # 设置最小宽度
        max_college_len = max(max_college_len, len("学院") + 2)
        max_major_len = max(max_major_len, len("专业名称") + 2)
        max_yl_len = max(max_yl_len, len("余量") + 2)
        max_sqrs_len = max(max_sqrs_len, len("已申请人数") + 2)
        max_ratio_len = max(max_ratio_len, len("报录比") + 2)
        
        # 打印表头
        header = (f"{'学院':<{max_college_len}}") + \
                 (f"{'专业名称':<{max_major_len}}") + \
                 (f"{'余量':^{max_yl_len}}") + \
                 (f"{'已申请人数':^{max_sqrs_len}}") + \
                 (f"{'报录比':^{max_ratio_len}}")
        
        # 打印分隔线
        separator = "-" * (max_college_len + max_major_len + max_yl_len + max_sqrs_len + max_ratio_len)
        
        print("\n" + Colors.blue("=" * len(separator)))
        print(Colors.green(header))
        print(Colors.blue(separator))
        
        # 打印数据
        for item in major_data:
            row = (f"{item['学院']:<{max_college_len}}") + \
                  (f"{item['专业名称']:<{max_major_len}}") + \
                  (f"{item['余量']:^{max_yl_len}}") + \
                  (f"{item['已申请人数']:^{max_sqrs_len}}") + \
                  (f"{item['报录比']:^{max_ratio_len}}")
            
            # 根据报录比设置颜色
            if item["报录比"] == "无名额":
                print(Colors.red(row))
            elif item["报录比"] >= 1.0:
                print(Colors.yellow(row))
            else:
                print(row)
        
        print(Colors.blue("=" * len(separator)))
        
        # 打印统计信息
        self._print_statistics(major_data)
    
    def _print_statistics(self, major_data: List[Dict[str, any]]) -> None:
        """打印统计信息"""
        total_majors = len(major_data)
        total_slots = sum(item["余量"] for item in major_data)
        total_applications = sum(item["已申请人数"] for item in major_data)
        
        # 计算平均报录比（仅考虑有剩余名额的专业）
        valid_ratios = [item["报录比"] for item in major_data if item["报录比"] != "无名额"]
        avg_ratio = round(sum(valid_ratios) / len(valid_ratios), 2) if valid_ratios else 0
        
        # 计算无名额专业数
        no_slot_majors = sum(1 for item in major_data if item["余量"] == 0)
        
        print(f"\n{Colors.blue('统计信息：')}")
        print(f"总专业数: {Colors.green(total_majors)}")
        print(f"总剩余名额: {Colors.green(total_slots)}")
        print(f"总申请人数: {Colors.green(total_applications)}")
        print(f"平均报录比: {Colors.green(avg_ratio)}")
        print(f"无名额专业数: {Colors.red(no_slot_majors)}")
        print(f"有名额专业数: {Colors.green(total_majors - no_slot_majors)}")
    
    def load_json_data(self, filename: str = "major_transfer_data.json") -> Optional[List[Dict[str, any]]]:
        """从JSON文件加载专业数据"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"{Colors.green('成功从JSON文件加载数据！')} 文件: {filename}")
            return data
        except Exception as e:
            print(f"{Colors.red(f'从JSON文件加载数据时出现错误: {e}')}")
            return None
    
    def set_driver(self, driver):
        """设置浏览器驱动"""
        self.driver = driver
