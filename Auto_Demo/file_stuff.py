from docx import Document
from docx.shared import Inches
from pathlib import Path

# 打开现有的Word文档或者创建一个新的空白文档
p=Path.home()
document = Document(p/'Downloads/xiaoyu/家教/2.2幂函数与二次函数生.docx')
 
# 获取要插入表格的位置（这里选择第二页）
target_page = document.sections[0].start_type
 
# 计算目标位置相对于页边距的偏移量
offset_left = Inches(0.5) # 左侧偏移量为0.5英寸
offset_top = Inches(2)   # 上方偏移量为2英寸
 
# 将光标移动到目标位置并插入表格
cursor = target_page + offset_left * 72, (target_page - offset_top) * 72
table = document.add_table(rows=3, cols=4, style='Table Grid')
 
# 设置表格内容
for row in table.rows:
    for cell in row.cells:
        paragraph = cell.paragraphs[0]
        run = paragraph.add_run()
        run.text = 'Cell'
 
# 保存修改后的Word文档
document.save(p/'Downloads/xiaoyu/家教/modified.docx')
