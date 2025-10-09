import streamlit as st
from bokeh.models.widgets import Button
from bokeh.models import CustomJS
from streamlit_bokeh_events import streamlit_bokeh_events
import requests
import re
import langid
import time

st.set_page_config(page_title="懒人英语翻译神器", page_icon="📖", layout="centered")

stt_button = Button(label="开始英翻汉", width=100)

sysmenu = '''
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
</style>
'''
st.markdown(sysmenu,unsafe_allow_html=True)

def translate(text, target_language, key):
    url = 'https://translate.google.cn/_/TranslateWebserverUi/data/batchexecute?rpcids=MkEWBc&f.sid=-2984828793698248690&bl=boq_translate-webserver_20201221.17_p0&hl=zh-CN&soc-app=1&soc-platform=1&soc-device=1&_reqid=5445720&rt=c'
    headers = {
      'origin': 'https://translate.google.cn',
      'referer': 'https://translate.google.cn/',
      'sec-fetch-dest': 'empty',
      'sec-fetch-mode': 'cors',
      'sec-fetch-site': 'same-origin',
      'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36',
      'x-client-data': 'CIW2yQEIpbbJAQjEtskBCKmdygEIrMfKAQj2x8oBCPfHygEItMvKAQihz8oBCNzVygEIi5nLAQjBnMsB',
      'Decoded':'message ClientVariations {repeated int32 variation_id = [3300101, 3300133, 3300164, 3313321, 3318700, 3318774, 3318775, 3319220, 3319713, 3320540, 3329163, 3329601];}',
      'x-same-domain': '1'
      }
    data = {'f.req': f'[[["MkEWBc","[[\\"{text}\\",\\"auto\\",\\"{target_language}\\",true],[null]]",null,"generic"]]]'}
    res = requests.post(url, headers=headers, data=data).text
    temp = re.findall(r'\\(.*?)\\', res)
    yiwen=str(temp[key]).replace('"','')
    return st.success(yiwen)


stt_button.js_on_event("button_click", CustomJS(code="""
    var recognition = new webkitSpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;

    recognition.onresult = function (e) {
        var value = "";
        for (var i = e.resultIndex; i < e.results.length; ++i) {
            if (e.results[i].isFinal) {
                value += e.results[i][0].transcript;
            }
        }
        if ( value != "") {
            document.dispatchEvent(new CustomEvent("GET_TEXT", {detail: value}));
        }
    }
    recognition.start();
    """))

result = streamlit_bokeh_events(
    stt_button,
    events="GET_TEXT",
    key="listen",
    refresh_on_update=False,
    override_height=75,
    debounce_time=0)
if result:
    if "GET_TEXT" in result:
            content = result.get("GET_TEXT")
            st.write(content)
            time.sleep(0.2)
            translate(str(content),"zh",3)
# 实现原理
# 本次的在线英语翻译成汉语的工具主要实现原理为：
# 使用streamlit_bokeh_events获取英文内容，然后转为英语。
# 捕获到英文后，采用谷歌在线翻译工具，将识别出来的英文翻译成汉语并打印在屏幕上。
# 这款工具可以应用在哪些场景下，怎么用呢？
# 英语听力不是特别好的朋友可以把这款工具部署在服务器上，然后通过手机访问或者通过笔记本电脑访问哦，当你的朋友说英文的时候，只要我们能够采集到对方的英文发音，背景噪音不是特别明显的话，我们应该可以看到对应的英文、中文会同时显示在屏幕上哦！

# 前期发布过的谷歌在线翻译工具文章链接在这里：
# https://mp.weixin.qq.com/s?__biz=MzU0Mzc1MzcwNA==&mid=2247484199&idx=1&sn=58c7d7a6f9eb2a78935a6fef995bac2e&chksm=fb07d7a0cc705eb6ed1f1aca4df055c64fbbf05263f4f1945ad1455b3c3b1c77d0d3c347e2c4#rd
