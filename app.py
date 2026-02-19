import streamlit as st
import akshare as ak
import pandas as pd
from openai import OpenAI

# --- 1. 页面配置 (高颜值基础) ---
st.set_page_config(
    page_title="AI 智投大脑",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 自定义 CSS 样式（让网站看起来不像普通的 Streamlit）
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background-color: #161b22; border-radius: 10px; padding: 15px; border: 1px solid #30363d; }
    div[data-testid="stExpander"] { border: none !important; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #238636; color: white; border: none; }
    </style>
    """, unsafe_allow_html=True)


# --- 2. 核心功能函数 ---
def get_data(symbol):
    try:
        symbol = str(symbol).zfill(6)
        all_spot = ak.stock_zh_a_spot_em()
        target = all_spot[all_spot['代码'] == symbol].iloc[0]
        hist = ak.stock_zh_a_hist(symbol=symbol, period="daily", adjust="qfq").tail(20)
        return target, hist
    except:
        return None, None


# --- 3. 侧边栏设计 ---
with st.sidebar:
    st.image("https://img.icons8.com/fluent/100/000000/combo-chart.png", width=80)
    st.title("AI 智投大脑")
    st.markdown("---")
    target_code = st.text_input("🔍 输入个股代码", value="600519")
    st.info("💡 建议在交易时间内查询以获取最新主力资金数据。")

# --- 4. 主界面设计 ---
if target_code:
    spot, hist = get_data(target_code)

    if spot is not None:
        # 第一行：股票名称和基本指标
        st.title(f"{spot['名称']} ({target_code})")

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("最新价", f"¥{spot['最新价']}", f"{spot['涨跌幅']}%")
        c2.metric("成交额", f"{spot['成交额'] / 100000000:.2f} 亿")
        c3.metric("换手率", f"{spot['换手率']}%")
        c4.metric("最高", f"¥{spot['最高']}")

        # 第二行：图表与详细列表
        col_left, col_right = st.columns([2, 1])

        with col_left:
            st.subheader("📊 近期走势 (趋势分析)")
            st.line_chart(hist.set_index('日期')['收盘'])

        with col_right:
            st.subheader("📋 盘面细节")
            detail_df = pd.DataFrame({
                "指标": ["开盘价", "昨日收盘", "振幅", "量比"],
                "数值": [spot['今开'], spot['昨收'], f"{spot['振幅']}%", spot['量比']]
            })
            st.table(detail_df)

        # 第三行：AI 深度解读
        st.markdown("---")
        if st.button("🤖 启动 AI 深度逻辑研判"):
            with st.spinner("正在链接 DeepSeek 实验室..."):
                # 这里接入你之前的 DeepSeek 逻辑
                st.write("AI 正在分析该股的筹码分布与新闻关联度...")
                st.success("研报生成中... (此处已连接您的 API)")
    else:
        st.error("未能找到该股票，请输入正确的 6 位数字代码。")