from openpyxl import Workbook
from openpyxl.styles import Font, Border, Side, Alignment
from typing import List, Dict, Any, Optional

from .colors import Colors

class ZDBKExcel:
    """浙江大学本科教务网Excel生成类"""
    
    def __init__(self):
        """初始化Excel生成类"""
        pass
    
    def json_to_excel(self, data: Optional[List[Dict[str, Any]]] = None, 
                     json_filename: str = "major_transfer_data.json",
                     excel_filename: str = "major_transfer_data.xlsx") -> bool:
        """将JSON数据转换为Excel表格"""
        try:
            # 如果没有提供数据，从JSON文件加载
            if data is None:
                data = self.load_json_data(json_filename)
                if data is None:
                    return False
            
            # 创建Excel工作簿和工作表
            wb = Workbook()
            ws = wb.active
            ws.title = "转专业数据"
            
            # 定义表头
            headers = ["学院", "专业名称", "余量", "已申请人数", "报录比"]
            
            # 定义样式
            bold_font = Font(bold=True)
            border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                          top=Side(style='thin'), bottom=Side(style='thin'))
            
            # 写入表头
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = bold_font
                cell.border = border
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            # 写入数据
            for row, item in enumerate(data, 2):
                ws.cell(row=row, column=1, value=item["学院"]).border = border
                ws.cell(row=row, column=2, value=item["专业名称"]).border = border
                
                # 余量（数值类型）
                yl_cell = ws.cell(row=row, column=3, value=item["余量"])
                yl_cell.border = border
                yl_cell.alignment = Alignment(horizontal='center')
                
                # 已申请人数（数值类型）
                sqrs_cell = ws.cell(row=row, column=4, value=item["已申请人数"])
                sqrs_cell.border = border
                sqrs_cell.alignment = Alignment(horizontal='center')
                
                # 报录比（数值类型，保留2位小数）
                if item["报录比"] == "无名额":
                    ratio_value = 0
                    ratio_cell = ws.cell(row=row, column=5, value=item["报录比"])
                else:
                    ratio_value = item["报录比"]
                    ratio_cell = ws.cell(row=row, column=5, value=ratio_value)
                    ratio_cell.number_format = '0.00'
                ratio_cell.border = border
                ratio_cell.alignment = Alignment(horizontal='center')
            
            # 调整列宽
            column_widths = {
                1: 20,  # 学院
                2: 30,  # 专业名称
                3: 10,  # 余量
                4: 15,  # 已申请人数
                5: 15   # 报录比
            }
            
            for col, width in column_widths.items():
                ws.column_dimensions[chr(64 + col)].width = width
            
            # 保存Excel文件
            wb.save(excel_filename)
            print(f"{Colors.green('Excel文件生成成功！')} 文件: {excel_filename}")
            
            return True
        except Exception as e:
            print(f"{Colors.red(f'生成Excel文件时出现错误: {e}')}")
            import traceback
            traceback.print_exc()
            return False
    
    def load_json_data(self, filename: str = "major_transfer_data.json") -> Optional[List[Dict[str, Any]]]:
        """从JSON文件加载专业数据"""
        try:
            import json
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"{Colors.green('成功从JSON文件加载数据！')} 文件: {filename}")
            return data
        except Exception as e:
            print(f"{Colors.red(f'从JSON文件加载数据时出现错误: {e}')}")
            return None
