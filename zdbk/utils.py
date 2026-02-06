import urllib.parse
import json
import os
from typing import Dict, Tuple, Optional, List

from .colors import Colors

def format_params(params: Dict[str, str]) -> str:
    """将参数字典格式化为URL编码字符串"""
    return urllib.parse.urlencode(params)

def load_config(config_file: str = 'config.json') -> Tuple[Optional[str], Optional[str]]:
    """从配置文件加载用户名和密码"""
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config.get('username'), config.get('password')
    except Exception as e:
        print(Colors.red(f"加载配置文件时出现错误: {e}"))
        return None, None

def save_cookies(cookies: List[Dict[str, str]], cookie_file: str = 'cookies.json') -> bool:
    """将cookie保存到文件"""
    try:
        with open(cookie_file, 'w', encoding='utf-8') as f:
            json.dump(cookies, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(Colors.red(f"保存cookie时出现错误: {e}"))
        return False

def load_cookies(cookie_file: str = 'cookies.json') -> Optional[List[Dict[str, str]]]:
    """从文件加载cookie"""
    try:
        if not os.path.exists(cookie_file):
            return None
        with open(cookie_file, 'r', encoding='utf-8') as f:
            cookies = json.load(f)
        return cookies
    except Exception as e:
        print(Colors.red(f"加载cookie时出现错误: {e}"))
        return None

def cookies_to_dict(cookies: List[Dict[str, str]]) -> Dict[str, str]:
    """将selenium cookie列表转换为字典格式"""
    cookie_dict = {}
    for cookie in cookies:
        cookie_dict[cookie['name']] = cookie['value']
    return cookie_dict
