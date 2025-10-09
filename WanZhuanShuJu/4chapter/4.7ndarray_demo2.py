#字典统计英文单词词频

poem_en="The LILY PRO CHICKLET is a sick new design by pro rider, Lily Anderson. She cleaned up on the competition circuit this year, winning the Japan Open, the Dubai Championship, the Hong Kong Championship and she was the WWA's Champion with her win at the Nautique Masters. "

poem_list=poem_en.split()#把单词分隔开
p_dict={}#键为单词,值为频率 如果单词不在字典中,值=1,如果在字典中就再+1
for item in poem_list:#对每个单词做标点符号处理
    #print(item)
    if item[-1] in ',.\'"':#判断最后一个字符是不是包含这些标点符号
         item=item[:-1]#如果是的话把他们去掉
         #print(item)
    if item not in p_dict:
         p_dict[item]=1
    else:
         p_dict[item]+=1
    #p_dict[item]=p_dict.get(item,0)+1上面四行代码可用这一行代码替代
    #get方法默认值设为0,如果单词第一次出现,则get值为0,如果这个单词在字典中则返回这个单词原先的词频
print(p_dict)

#小结:程序是成功的,我也能理解