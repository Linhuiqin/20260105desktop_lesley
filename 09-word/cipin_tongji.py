

import pandas as pd
from collections import Counter
import re

# 加载 Excel 文件
file_path = "/Users/linzhiying/Downloads/家教/"
df = pd.read_excel(file_path+"冰与火之歌.1-3.xlsx")

# 提取目标列的数据（假设是 'Text' 列）
text_data = df['Words'].dropna().astype(str).str.cat(sep=' ')

# 清洗数据：仅保留英文单词
words = re.findall(r'\b[a-zA-Z]+\b', text_data.lower())

# 统计词频
word_counts = Counter(words)

# 获取前 2000 个高频词汇及其频率
top_2000_words = dict(word_counts.most_common(2000))

print(top_2000_words)


# 将结果转为 DataFrame 并导出至新的 Excel 文件
result_df = pd.DataFrame(list(top_2000_words.items()), columns=['Word', 'Frequency'])
output_file_path = file_path+'top_2000_words.xlsx'
result_df.to_excel(output_file_path, index=False)

print(f"Top 2000 words saved to {output_file_path}")