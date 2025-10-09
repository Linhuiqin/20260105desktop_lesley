import openpyxl,os

wb=openpyxl.load_workbook('/Users/apple/Downloads/家教/三亚外国语/班级课表1.xlsx')
#返回的是work book对象,它表示这个Excel文件,可以理解为打开了这个excel文件.一个Excel文件就是一个饿workbook对象
#因为Excel文件中含有多个工作表sheets,所以下一步是获取工作表.一个工作表就是一个worksheet对象
#可以使用 Workbook 对象的 active 属性来获取工作簿的活动工作表
allsheetnames=wb.sheetnames#获取该Excel表格中的所有工作表sheet名称
print(allsheetnames)
sheet=wb['班级课表']#从Excel中获取工作表
print(sheet,type(sheet),sheet.title)

cell1=sheet['A2'].value#给定位置从工作表中获取某个特定单元格的值
#还具有 row、column 和 coordinate 属性，这些属性提供单元格的位置信息
print(sheet.max_column,sheet.max_row)#最大列数和最大行数,注意表格中的列是用字母表示
#要将字母转换为数字，请调用 openpyxl.utils.column_index_from_string（） 函数。
# 要将数字转换为字母，请调用 openpyxl.utils.get_column_letter（） 函数
from openpyxl.utils import get_column_letter, column_index_from_string
from openpyxl.utils import get_column_letter, column_index_from_string
newcolumn=get_column_letter(sheet.max_column) #把程序获取的最大列数转化为了字母格式
print(newcolumn)
#把字母列数转化为数字列数
print(column_index_from_string('AA'))

#选定工作区,获取指定区域的单元格内容,用到了slice切片
import openpyxl
tuple(sheet['A1':'C3']) # Get all cells from A1 to C3.
for rowOfCellObjects in sheet['A1':'C3']:
       for cellObj in rowOfCellObjects:
          print(cellObj.coordinate, cellObj.value)
       print('--- END OF ROW ---')

#如果是想访问特定行或者特定列中的单元格内容,可以使用rows和columns
import openpyxl
list(sheet.columns)[1] #  获取第二列的单元格。
for cellObj in list(sheet.columns)[1]:
        print(cellObj.value) 