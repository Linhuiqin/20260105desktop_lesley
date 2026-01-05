# import shutil,os
from docx import Document
from pathlib import Path
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.shared import Inches
from docx.enum.style import WD_STYLE_TYPE
'''Document：是一个 Word 文档 对象，不同于 VBA 中 Worksheet 的概念，Document 是独立的，
打开不同的 Word 文档，就会有不同的 Document 对象，相互之间没有影响
Paragraph：是段落，一个 Word 文档由多个段落组成，当在文档中输入一个回车键，就会成为新的段落，
输入 shift + 回车，不会分段
Run 表示一个节段，每个段落由多个 节段  段落 对象有个 Run 列表'''
p=Path.home()
# #shutil.copy(p/'Downloads/小雨/user_log.txt',p/'Downloads/小雨/a/copy_stuff.txt')
# #可以复制到 指定文件夹中且指定名称的文件中,或者就是的单纯复制过去,不改变文件名称

# shutil.copytree(p/'Downloads/小雨',p/'Downloads/小雨2')
# #复制整个文件夹到指定文件夹,如果指定文件夹存在,会报错

import docx
'''doc.paragraphs[0].text指文档第1行的内容
    doc.paragraphs[9].runs指文档第10行分段表示(由文本内容不同为依据分段)
'''
doc=Document(p/'Downloads/xiaoyu/家教/专题2.3 二次函数与一元二次方程（重点题型解题技巧）（解析版）.docx')
doc2=Document(p/'Downloads/xiaoyu/家教/2.2幂函数与二次函数生.docx')
doc3=Document(p/'Downloads/xiaoyu/家教/薄弱的知识点汇总.docx')
print(doc2.paragraphs[0].text)#第一行内容
doc3.paragraphs[0]

#这是创建一个新表格,2行8列
table3=doc3.add_table(rows=2,cols=8,style='Table Grid')
#table3.alignment = WD_TABLE_ALIGNMENT.CENTER#好像是表格在文档中居中对齐?加入没什么变化


#固定列宽和行高
table3.autofit=False
for i in range(8):
    table3.columns[i].width=Inches(0.9)#设置列宽
table3.rows[0].height=Inches(0.37)#设置第一行行高
table3.rows[1].height=Inches(0.37)#设置第二行行高

#获取第一个单元格的边框对象
# border=table3.cell(0,0).border
# border.line_style=docx.enum.table.WD_ALIGN_PARAGRAPH
# border.width=docx.shared.Pt(3)#设置边框粗细3磅

#合并单元格
table3.cell(1,4).merge(table3.cell(1,5))
table3.cell(1,6).merge(table3.cell(1,7))

#填充表格数据
data=[]
cells1=table3.rows[0].cells#一行一行地写内容
cells1[0].text='教师姓名'#第一行第一列写入内容
cells1[1].text='林惠琴'
cells1[2].text='学生姓名'
cells1[4].text='首课时间'
cells1[6].text='本课时间'
cells2=table3.rows[1].cells#定位到表格中的第二行
cells2[0].text='学习科目'
cells2[1].text='数学'
cells2[2].text='上课年级'
cells2[3].text=''
cells2[4].text='教材版本'
cells2[6].text='人教版'

#设置表格文字加粗
for i in range(7):
    try:
        if i%2==0:
            cells1[i].paragraphs[0].runs[0].bold=True

        # 设置对齐方式-水平居中和垂直居中
        cells1[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cells1[i].vertical_alignment = WD_ALIGN_PARAGRAPH.CENTER

        #修改文本字体
        cells1[i].paragraphs[0].runs[0].font.name = '宋体(正文)'

        #修改文本字体大小
        cells1[i].paragraphs[0].runs[0].font.size=docx.shared.Pt(9)
        i=i+1
    except Exception as err:
        print(err)
for i in range(7):
    try:
        if i%2==0&i!=6:
            cells2[i].paragraphs[0].runs[0].bold=True
        # 设置对齐方式
        cells2[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cells2[i].vertical_alignment = WD_ALIGN_PARAGRAPH.CENTER

        cells2[i].paragraphs[0].runs[0].font.name = '宋体(正文)'#修改文本字体
        cells2[i].paragraphs[0].runs[0].font.size=docx.shared.Pt(9)#修改文本字体大小
        i=i+1
    except Exception as err:
        print(err)

# 设置颜色
#cells2[i].paragraphs[0].runs[0].color.rgb = RGBColor(255, 0, 0)  # 红色
        
#写入新内容
for i in range(10):
    doc3.add_paragraph().add_run(doc2.paragraphs[i].text)
doc3.save(p/'Downloads/xiaoyu/家教/薄弱的知识点汇总.docx')