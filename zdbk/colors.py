class Colors:
    """控制台颜色输出工具类"""
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    
    @staticmethod
    def yellow(text: str) -> str:
        """返回黄色文本"""
        return f"{Colors.YELLOW}{text}{Colors.RESET}"
    
    @staticmethod
    def green(text: str) -> str:
        """返回绿色文本"""
        return f"{Colors.GREEN}{text}{Colors.RESET}"
    
    @staticmethod
    def red(text: str) -> str:
        """返回红色文本"""
        return f"{Colors.RED}{text}{Colors.RESET}"
    
    @staticmethod
    def blue(text: str) -> str:
        """返回蓝色文本"""
        return f"{Colors.BLUE}{text}{Colors.RESET}"
