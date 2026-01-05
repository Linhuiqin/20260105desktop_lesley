import streamlit as st
import pandas as pd
import json
import os
import random
import re
import time
from datetime import datetime

# --- 尝试导入文档解析库 ---
try:
    import pdfplumber
except ImportError:
    pdfplumber = None
try:
    from docx import Document
except ImportError:
    Document = None

# --- 配置与常量 ---
DATA_FILE = "vocab_db.json"
BATCH_SIZE = 10  # 每组练习数量
st.set_page_config(page_title="单词特训营", layout="wide", page_icon="🎓")

# --- CSS 样式美化 ---
st.markdown("""
<style>
    .big-word { font-size: 36px; font-weight: 800; color: #1E88E5; text-align: center; margin: 20px 0; }
    .definition-text { font-size: 24px; color: #424242; text-align: center; margin: 20px 0; }
    .correct-ans { color: green; font-weight: bold; }
    .wrong-ans { color: red; font-weight: bold; }
    div.stButton > button:first-child { width: 100%; height: 50px; font-size: 18px; }
</style>
""", unsafe_allow_html=True)

# --- 核心逻辑函数 ---

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"words": [], "sentences": []}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"words": [], "sentences": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def parse_content(text):
    """
    解析多种格式：
    1. apple 苹果 (空格分隔)
    2. apple苹果 (无空格，粘连)
    3. ice cream 冰淇淋 (英文带空格)
    4. mother-in-law 岳母 (连字符)
    """
    parsed = []
    lines = text.split('\n')
    # 正则逻辑：
    # ^([a-zA-Z\s\-]+?)  -> 捕获组1：以英文开头，包含空格或连字符，非贪婪匹配
    # \s*                -> 可能存在的空格
    # ([\u4e00-\u9fa5].*)$ -> 捕获组2：以中文开头直到行尾
    pattern = re.compile(r'^([a-zA-Z\s\-]+?)\s*([\u4e00-\u9fa5].*)$')
    
    for line in lines:
        line = line.strip()
        if not line: continue
        
        match = pattern.match(line)
        if match:
            word = match.group(1).strip()
            definition = match.group(2).strip()
            parsed.append({"word": word, "definition": definition})
        else:
            # 备用：如果没有中文，或者全是英文，尝试按最后一个空格分割
            parts = line.rsplit(maxsplit=1)
            if len(parts) == 2:
                 parsed.append({"word": parts[0].strip(), "definition": parts[1].strip()})
    return parsed

def read_file(uploaded_file):
    content = ""
    if uploaded_file.type == "text/plain":
        content = str(uploaded_file.read(), "utf-8")
    elif uploaded_file.type == "application/pdf":
        if pdfplumber:
            with pdfplumber.open(uploaded_file) as pdf:
                for page in pdf.pages:
                    txt = page.extract_text()
                    if txt: content += txt + "\n"
    elif "wordprocessingml" in uploaded_file.type:
        if Document:
            doc = Document(uploaded_file)
            for para in doc.paragraphs:
                content += para.text + "\n"
    return parse_content(content)

# --- Session State 初始化 ---
if 'learning_mode' not in st.session_state:
    st.session_state.learning_mode = 'idle' # idle, phase1, phase2
if 'batch_words' not in st.session_state:
    st.session_state.batch_words = [] # 当前10个单词的完整信息
if 'p1_queue' not in st.session_state:
    st.session_state.p1_queue = [] # 阶段1待处理队列
if 'p2_queue' not in st.session_state:
    st.session_state.p2_queue = [] # 阶段2待处理队列
if 'current_options' not in st.session_state:
    st.session_state.current_options = None # 阶段1的选项缓存
if 'p2_feedback' not in st.session_state:
    st.session_state.p2_feedback = None # 阶段2的错误反馈状态

# --- 界面布局 ---

tab1, tab2, tab3, tab4 = st.tabs(["📤 录入与上传", "🧠 单词特训", "✍️ 造句练习", "⚙️ 管理库"])

# === Tab 1: 录入 ===
with tab1:
    st.header("导入数据")
    st.caption("支持格式：`word definition` / `worddefinition` / `word word def`")
    
    col_input, col_file = st.columns(2)
    new_items = []
    
    with col_input:
        txt = st.text_area("粘贴文本 (一行一条)", height=200, placeholder="apple 苹果\nbanana香蕉")
        if txt: new_items.extend(parse_content(txt))
        
    with col_file:
        files = st.file_uploader("上传文件 (支持批量)", type=['txt','pdf','docx'], accept_multiple_files=True)
        if files:
            for f in files:
                new_items.extend(read_file(f))
    
    if new_items:
        df = pd.DataFrame(new_items)
        st.write(f"预览解析结果 ({len(df)} 条):")
        st.dataframe(df.head(5), use_container_width=True)
        
        if st.button("💾 保存并去重", type="primary"):
            data = load_data()
            existing_words = {w['word'].lower() for w in data['words']}
            count = 0
            for item in new_items:
                if item['word'].lower() not in existing_words and item['word'].strip():
                    data['words'].append({
                        "word": item['word'],
                        "definition": item['definition'],
                        "status": "unmastered",
                        "attempts": 0,
                        "created_at": datetime.now().strftime("%Y-%m-%d"),
                        "mastered_at": None
                    })
                    existing_words.add(item['word'].lower())
                    count += 1
            save_data(data)
            st.success(f"成功入库 {count} 个新单词！")

# === Tab 2: 单词学习 (核心逻辑) ===
with tab2:
    data = load_data()
    unmastered = [w for w in data['words'] if w['status'] == 'unmastered']
    
    # 状态：空闲，准备开始
    if st.session_state.learning_mode == 'idle':
        st.subheader("开始新一轮练习")
        st.metric("剩余待掌握单词", len(unmastered))
        
        if len(unmastered) == 0:
            st.success("🎉 所有单词都已掌握！")
        else:
            if st.button("开始一组 (10个)"):
                # 抽取10个
                batch = random.sample(unmastered, min(BATCH_SIZE, len(unmastered)))
                st.session_state.batch_words = batch
                st.session_state.p1_queue = batch.copy() # 阶段1队列
                st.session_state.p2_queue = [] # 阶段2队列将在阶段1完成后填充
                st.session_state.learning_mode = 'phase1'
                st.session_state.current_options = None
                st.rerun()

    # 阶段一：词义选择
    elif st.session_state.learning_mode == 'phase1':
        # 检查是否完成
        if not st.session_state.p1_queue:
            st.success("✅ 第一阶段：词义认知 完成！")
            time.sleep(1)
            # 进入阶段二，填充队列
            st.session_state.learning_mode = 'phase2'
            st.session_state.p2_queue = st.session_state.batch_words.copy()
            random.shuffle(st.session_state.p2_queue)
            st.rerun()
            
        current_word = st.session_state.p1_queue[0]
        
        # 进度条
        total = len(st.session_state.batch_words)
        # 剩余队列长度不代表进度，因为错题会回流。
        # 用 batch中 还没有通过 phase1 的数量来算
        # 简单处理：显示阶段标题
        st.info("📌 阶段一：词义选择 (选对后进入下一词，选错需重试)")
        st.markdown(f"<div class='big-word'>{current_word['word']}</div>", unsafe_allow_html=True)
        
        # 生成选项 (保证不重复)
        if st.session_state.current_options is None:
            # 获取所有单词的释义，去重
            all_defs = list(set([w['definition'] for w in data['words'] if w['definition'] != current_word['definition']]))
            # 随机选3个错误选项
            if len(all_defs) < 3:
                distractors = all_defs 
            else:
                distractors = random.sample(all_defs, 3)
            
            options = distractors + [current_word['definition']]
            random.shuffle(options)
            st.session_state.current_options = options
        
        # 回调函数处理点击
        def handle_p1_choice(choice):
            if choice == current_word['definition']:
                st.toast("正确! 👏")
                # 移出队列
                st.session_state.p1_queue.pop(0)
                # 清除选项缓存，以便下一个词生成新选项
                st.session_state.current_options = None
            else:
                st.toast(f"❌ 错误。正确是: {current_word['definition']}", icon="⚠️")
                # 移到队尾
                w = st.session_state.p1_queue.pop(0)
                st.session_state.p1_queue.append(w)
                st.session_state.current_options = None # 刷新选项顺序
        
        # 显示按钮
        cols = st.columns(2)
        for idx, opt in enumerate(st.session_state.current_options):
            cols[idx % 2].button(opt, key=f"btn_{idx}", on_click=handle_p1_choice, args=(opt,))
            
    # 阶段二：单词拼写
    elif st.session_state.learning_mode == 'phase2':
        if not st.session_state.p2_queue:
            st.balloons()
            st.success("🏆 本组练习全部完成！单词已移入掌握库。")
            if st.button("返回首页"):
                st.session_state.learning_mode = 'idle'
                st.rerun()
        else:
            current_word = st.session_state.p2_queue[0]
            st.info("📌 阶段二：单词拼写 (输入后回车)")
            
            # 显示释义
            st.markdown(f"<div class='definition-text'>{current_word['definition']}</div>", unsafe_allow_html=True)
            
            # 错误反馈展示区 (如果有)
            if st.session_state.p2_feedback:
                st.markdown(f"""
                <div style='background-color:#ffebee; padding:15px; border-radius:10px; text-align:center; margin-bottom:10px;'>
                    <div style='color:red; font-weight:bold;'>❌ 拼写错误</div>
                    <div style='color:green; font-size:20px;'>正确答案：{st.session_state.p2_feedback['ans']}</div>
                    <div style='color:gray;'>请记住拼写，进入下一轮练习</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("知道了，下一个"):
                    # 清除反馈，把错误单词放回队尾，开始新的循环
                    st.session_state.p2_feedback = None
                    w = st.session_state.p2_queue.pop(0)
                    st.session_state.p2_queue.append(w)
                    st.rerun()
            
            else:
                # 输入框
                def check_spelling():
                    user_val = st.session_state.input_spelling.strip()
                    if not user_val: return
                    
                    if user_val.lower() == current_word['word'].lower():
                        st.toast("✅ 拼写正确！")
                        # 更新数据库状态
                        for w in data['words']:
                            if w['word'] == current_word['word']:
                                w['status'] = 'mastered'
                                w['attempts'] = w.get('attempts', 0) + 1
                                w['mastered_at'] = datetime.now().strftime("%Y-%m-%d %H:%M")
                                break
                        save_data(data)
                        
                        # 移出队列
                        st.session_state.p2_queue.pop(0)
                        # 清空输入框
                        st.session_state.input_spelling = ""
                    else:
                        # 错误：记录尝试次数，设置反馈状态
                        for w in data['words']:
                            if w['word'] == current_word['word']:
                                w['attempts'] = w.get('attempts', 0) + 1
                                break
                        save_data(data)
                        # 设置反馈，阻塞界面等待用户确认
                        st.session_state.p2_feedback = {"ans": current_word['word']}
                        st.session_state.input_spelling = ""

                st.text_input("请输入单词:", key="input_spelling", on_change=check_spelling)
                st.caption("提示：不区分大小写，输入完按回车提交")

    # 退出按钮
    if st.session_state.learning_mode != 'idle':
        st.divider()
        if st.button("⏹ 结束本次练习", type="secondary"):
            st.session_state.learning_mode = 'idle'
            st.session_state.p2_feedback = None
            st.rerun()

# === Tab 3: 造句练习 ===
with tab3:
    st.header("中译英造句")
    data = load_data()
    
    # 简单的添加语句入口
    with st.expander("➕ 添加新语句"):
        c1, c2 = st.columns(2)
        new_en = c1.text_input("英文原句")
        new_cn = c2.text_input("中文释义")
        if st.button("添加"):
            if new_en and new_cn:
                data['sentences'].append({"english": new_en, "chinese": new_cn})
                save_data(data)
                st.success("添加成功")
                
    if not data['sentences']:
        st.warning("暂无语句数据")
    else:
        if 'sent_idx' not in st.session_state:
            st.session_state.sent_idx = random.randint(0, len(data['sentences'])-1)
            st.session_state.sent_show_ans = False
            
        current_sent = data['sentences'][st.session_state.sent_idx]
        
        st.subheader(f"请翻译：{current_sent['chinese']}")
        user_trans = st.text_area("你的翻译:", height=100)
        
        col_check, col_next = st.columns([1, 4])
        
        if col_check.button("检查 / 显示答案"):
            st.session_state.sent_show_ans = True
            
        if st.session_state.sent_show_ans:
            st.markdown("---")
            st.markdown(f"**参考答案:** `{current_sent['english']}`")
            # 简单着色反馈
            if user_trans.strip().lower() == current_sent['english'].strip().lower():
                st.success("完美匹配！💯")
            else:
                st.info("请对照参考答案进行修正。")
                
        if col_next.button("下一句"):
            st.session_state.sent_idx = random.randint(0, len(data['sentences'])-1)
            st.session_state.sent_show_ans = False
            st.rerun()

# === Tab 4: 库管理 ===
with tab4:
    data = load_data()
    
    st.subheader("单词库统计")
    df_words = pd.DataFrame(data['words'])
    if not df_words.empty:
        col1, col2 = st.columns(2)
        mastered_count = len(df_words[df_words['status']=='mastered'])
        col1.metric("已掌握", mastered_count)
        col2.metric("未掌握", len(df_words) - mastered_count)
        
        st.divider()
        st.subheader("列表管理")
        
        # 搜索与过滤
        search_term = st.text_input("搜索单词:")
        filter_status = st.radio("筛选状态", ["全部", "未掌握", "已掌握"], horizontal=True)
        
        view_df = df_words.copy()
        if filter_status == "未掌握":
            view_df = view_df[view_df['status'] == 'unmastered']
        elif filter_status == "已掌握":
            view_df = view_df[view_df['status'] == 'mastered']
            
        if search_term:
            view_df = view_df[view_df['word'].str.contains(search_term, case=False)]
            
        st.dataframe(view_df, use_container_width=True, height=300, 
                     column_config={"mastered_at": "掌握时间", "attempts": "练习次数"})
        
        st.markdown("### 操作")
        c1, c2, c3 = st.columns(3)
        target_word = c1.selectbox("选择单词进行操作", view_df['word'].unique() if not view_df.empty else [])
        
        if c2.button("🗑️ 删除该单词"):
            data['words'] = [w for w in data['words'] if w['word'] != target_word]
            save_data(data)
            st.success("已删除")
            time.sleep(0.5)
            st.rerun()
            
        if c3.button("🔄 切换掌握状态"):
            for w in data['words']:
                if w['word'] == target_word:
                    if w['status'] == 'mastered':
                        w['status'] = 'unmastered'
                        w['mastered_at'] = None
                    else:
                        w['status'] = 'mastered'
                        w['mastered_at'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            save_data(data)
            st.success("状态已更新")
            time.sleep(0.5)
            st.rerun()
    else:
        st.info("暂无数据")