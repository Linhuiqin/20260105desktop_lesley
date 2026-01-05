'''
目前已经实现了把PDF中的文字提取出来,根据空格或者符号对单词进行分割,最后保存在Excel表格中

下一步我要做的是,对表格中的所有单词进行词频统计.
'''


import pdfplumber,re
import pandas as pd
def pdf_to_excel(pdf_path, excel_path):
    all_words = []
    i=1

    pattern=r'[\s\W_]+'#匹配所有非字母数字字符和空白作为分隔符
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # 提取当前页文本
            text = page.extract_text(x_tolerance=1)#设置了x_tolerance=1参数,即横向自负和并阈值(像素)
            print(text)
            i=i+1
            if text:
                # 正则分割并过滤空字符串
                words = [word for word in re.split(pattern,text) if word]
                #列表推导式是python中一种简洁的创建列表的方法,通常用于将循环和条件判断结合起来生成新列表
                #基本结构是[expression for item in iterable if condition]
                #print(words,"---------------\n")
                all_words.extend(words)
            if i==500:
                break
    
    # 创建DataFrame并保存
    df = pd.DataFrame(all_words, columns=["Words"])
    df.to_excel(excel_path, index=False)
# 使用示例
path="/Users/linzhiying/Downloads/家教/"
pdf_to_excel(path+"[冰与火之歌.1-3].Martin,.George.RR.-.A.Song.of.Ice.and.Fire.-.All.3.Books.pdf", path+"冰与火之歌.1-3.xlsx")



