import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- 页面配置 ---
st.set_page_config(
    page_title="我的第一个交互小程序",
    page_icon="🚀",
    layout="centered"
)

# --- 应用标题 ---
st.title("🚀 欢迎来到我的Streamlit小程序！")
st.markdown("这是一个由 **Python** 驱动的交互式Web应用。")

# --- 侧边栏 ---
st.sidebar.header("控制面板")
user_name = st.sidebar.text_input("你的名字", value="朋友")
app_mode = st.sidebar.selectbox("选择功能", ["数据分析", "图表绘制", "趣味游戏"])

# --- 根据选择显示不同内容 ---
if app_mode == "数据分析":
    st.header("📊 数据分析")
    
    # 文件上传器
    uploaded_file = st.file_uploader("上传一个CSV文件", type=['csv'])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("文件上传成功！")
        
        # 显示数据
        st.subheader("数据预览")
        st.dataframe(df.head())
        
        # 基本统计
        if st.checkbox("显示数据统计"):
            st.subheader("数据统计")
            st.write(df.describe())
            
elif app_mode == "图表绘制":
    st.header("📈 图表绘制")
    
    # 滑块
    chart_data_len = st.slider("选择数据点数量", 50, 500, 100)
    
    # 生成随机数据
    chart_data = pd.DataFrame(
        np.random.randn(chart_data_len, 3),
        columns=['A系列', 'B系列', 'C系列']
    )
    
    # 选择图表类型
    chart_type = st.radio("选择图表类型", ("折线图", "面积图"))
    
    if chart_type == "折线图":
        st.line_chart(chart_data)
    else:
        st.area_chart(chart_data)
        
elif app_mode == "趣味游戏":
    st.header("🎮 猜数字游戏")
    
    # 会话状态 - 保存游戏数据
    if 'target_number' not in st.session_state:
        st.session_state.target_number = np.random.randint(1, 101)
    if 'attempts' not in st.session_state:
        st.session_state.attempts = 0
    
    st.write("我已经想了一个1到100之间的数字，你能猜出来吗？")
    
    # 数字输入
    guess = st.number_input("输入你的猜测：", min_value=1, max_value=100, step=1)
    
    if st.button("提交猜测"):
        st.session_state.attempts += 1
        
        if guess < st.session_state.target_number:
            st.error("📉 太小了！再试一次。")
        elif guess > st.session_state.target_number:
            st.error("📈 太大了！再试一次。")
        else:
            st.success(f"🎉 恭喜 {user_name}！你猜对了！")
            st.balloons()
            st.write(f"你用了 {st.session_state.attempts} 次猜中了数字 {st.session_state.target_number}。")
            
            # 重置游戏
            if st.button("再玩一次"):
                st.session_state.target_number = np.random.randint(1, 101)
                st.session_state.attempts = 0
                st.rerun()

# --- 页脚信息 ---
st.markdown("---")
st.markdown("由 *Streamlit* 强力驱动 | 轻松将Python代码变成Web应用")
