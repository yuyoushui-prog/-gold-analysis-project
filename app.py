import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from analysis import process_data, basic_statistics, yearly_analysis, monthly_pattern, weekly_pattern
from analysis import up_down_analysis, extreme_days, trend_analysis

st.set_page_config(page_title="黄金价格数据分析项目", page_icon="金", layout="wide")

st.markdown("""
<style>
    .main-header {font-size: 28px; font-weight: bold; color: #FFD700; }
    .section-header {font-size: 22px; font-weight: bold; color: #FFA500; border-bottom: 2px solid #FFA500; padding-bottom: 10px; margin-top: 30px;}
    .info-box {background-color: #f0f2f6; padding: 15px; border-radius: 5px; margin: 10px 0;}
    .stat-card {background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1);}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">📊 黄金价格(XAU/USD)历史数据分析项目</p>', unsafe_allow_html=True)
st.markdown("---")

with st.expander("ℹ️ 项目介绍", expanded=True):
    st.markdown("""
    ### 项目背景
    本项目对2004年至2025年共21年的黄金(XAU/USD)历史价格数据进行全面分析。
    
    ### 分析目标
    1. 探索黄金价格的历史走势规律
    2. 分析涨跌规律和周期性特征  
    3. 识别极端波动事件
    4. 提供技术指标分析
    
    ### 数据来源
    MetaTrader 4（MT4）外汇交易平台实时行情数据
    """)

DATA_PATH = "XAU_1d_data.csv"

@st.cache_data
def get_data():
    return process_data(DATA_PATH)

df = get_data()

sidebar = st.sidebar
sidebar.title("🧭 导航")

sidebar.markdown("""
### 功能页面
""")

page = sidebar.radio("选择分析页面", [
    "🏠 项目概览", 
    "📈 价格走势", 
    "📅 年度分析", 
    "📆 月度模式", 
    "📊 涨跌分析", 
    "⚡ 极端波动", 
    "📐 技术指标"
])

sidebar.markdown("---")
sidebar.markdown("### 💡 使用提示")
sidebar.info("""
- 使用左侧导航切换不同分析页面
- 图表支持缩放和保存为图片
- 时间选择器可筛选特定时间段
""")

if page == "🏠 项目概览":
    st.markdown('<p class="section-header">📊 项目概览 - 核心统计指标</p>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    stats = basic_statistics(df)
    
    with col1:
        st.metric("数据时间范围", f"{df['Date'].min().year}-{df['Date'].max().year}", f"{df['Date'].max().year - df['Date'].min().year}年")
    with col2:
        st.metric("总交易天数", f"{stats['总交易天数']:,}", "条记录")
    with col3:
        st.metric("最新收盘价", f"${df['Close'].iloc[-1]:.2f}", f"{df['Close'].iloc[-1] - df['Close'].iloc[-2]:.2f}")
    with col4:
        st.metric("历史最高价", f"${stats['收盘价最高']:.2f}", "历史新高")
    
    st.markdown("---")
    st.markdown("### 📋 详细统计指标说明")
    
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown("#### 价格统计")
        stat_detail = {
            '最高收盘价': f"${stats['收盘价最高']:.2f}",
            '最低收盘价': f"${stats['收盘价最低']:.2f}",
            '平均收盘价': f"${stats['平均收盘价']:.2f}",
            '收盘价标准差': f"${stats['收盘价标准差']:.2f}",
            '最高价(日内)': f"${stats['最高价']:.2f}",
            '最低价(日内)': f"${stats['最低价']:.2f}"
        }
        for k, v in stat_detail.items():
            st.write(f"**{k}**: {v}")
    
    with c2:
        st.markdown("#### 计算说明")
        st.markdown("""
        - **平均收盘价**: 所有交易日收盘价的算术平均
        - **标准差**: 反映价格波动程度，标准差越大波动越剧烈
        - **最高/最低价**: 历史最高和最低交易价格
        """)
    
    st.markdown("---")
    st.markdown("### 📊 收盘价分布直方图")
    
    st.markdown("""
    **图表说明**: 
    - 横轴为收盘价区间（美元/盎司）
    - 纵轴为落在该区间的交易日数量
    - 分布呈右偏态，说明大部分时间价格在较低水平，但有长期上涨趋势
    """)
    fig = px.histogram(df, x="Close", nbins=50, title="收盘价分布", 
                     labels={'Close': '收盘价 (美元/盎司)', 'count': '天数'},
                     color_discrete_sequence=['#FFD700'])
    fig.update_layout(bargap=0.1)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 💡 主要发现")
    
    st.success("""
    **1. 长期上涨趋势明显**
    - 黄金价格从2004年约400美元上涨至2025年约3300美元
    - 21年涨幅超过700%，年化复合收益率约10%
    
    **2. 价格分布特征**
    - 价格分布呈右偏分布，说明大多数时间价格处于相对低位
    - 但长期呈现明显上涨趋势
    
    **3. 波动特征**
    - 价格标准差较大，说明黄金价格波动较为剧烈
    - 高波动期通常出现在市场不确定时期
    """)

elif page == "📈 价格走势":
    st.markdown('<p class="section-header">📈 价格走势分析</p>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 选择分析时间段")
        start_date = st.date_input("开始日期", df['Date'].min().date())
    with col2:
        end_date = st.date_input("结束日期", df['Date'].max().date())
    
    mask = (df['Date'] >= pd.to_datetime(start_date)) & (df['Date'] <= pd.to_datetime(end_date))
    filtered_df = df.loc[mask]
    
    st.markdown(f"当前分析范围：{start_date} 至 {end_date}，共 {len(filtered_df)} 个交易日")
    
    st.markdown("---")
    st.markdown("### 📉 收盘价走势图")
    
    st.markdown("""
    **图表说明**:
    - **黄线**: 收盘价走势
    - **虚线**: 60日移动平均线（反映中长期趋势）
    - 可通过调整时间范围查看特定时期的价格表现
    """)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=filtered_df['Date'], y=filtered_df['Close'], 
                           mode='lines', name='收盘价', line=dict(color='#FFD700', width=2)))
    if 'MA60' in filtered_df.columns:
        fig.add_trace(go.Scatter(x=filtered_df['Date'], y=filtered_df['MA60'], 
                               mode='lines', name='60日均线', 
                               line=dict(color='#FF6B6B', width=1, dash='dash')))
    fig.update_layout(
        xaxis_title="日期",
        yaxis_title="价格 (美元/盎司)",
        hovermode="x unified",
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 成交量分布")
        st.markdown("""
        **说明**: 成交量反映市场活跃程度
        - 高成交量通常伴随价格大幅波动
        - 异常高成交量可能预示重大事件
        """)
        fig_vol = px.bar(filtered_df.iloc[::5], x='Date', y='Volume', 
                       title="成交量走势 (每5天采样)",
                       labels={'Volume': '成交量', 'Date': '日期'},
                       color_discrete_sequence=['#4ECDC4'])
        st.plotly_chart(fig_vol, use_container_width=True)
    
    with col2:
        st.markdown("### 📈 日收益率分布")
        st.markdown("""
        **说明**: 日收益率呈近似正态分布
        - 中心附近概率最大
        - 极端收益（大涨大跌）概率较小
        - 右尾略长，存在大涨可能性
        """)
        returns_df = filtered_df.dropna(subset=['Daily_Return'])
        fig_ret = px.histogram(returns_df, x='Daily_Return', nbins=50, 
                           title="日收益率分布 (%)",
                           labels={'Daily_Return': '收益率 (%)', 'count': '天数'},
                           color_discrete_sequence=['#95E1D3'])
        fig_ret.add_vline(x=0, line_dash="dash", line_color="red")
        st.plotly_chart(fig_ret, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 💡 走势分析要点")
    st.info("""
    1. **长期趋势**: 黄金价格整体呈上涨趋势，尤其是2020年后加速上涨
    
    2. **周期性波动**: 价格存在明显的周期性和季节性波动
    
    3. **成交量与价格关系**: 高成交量往往伴随价格大幅波动，是市场情绪的体现
    
    4. **收益率特征**: 日收益率大多在±2%以内，极端收益较为少见
    """)

elif page == "📅 年度分析":
    st.markdown('<p class="section-header">📅 年度分析 - 各年度表现</p>', unsafe_allow_html=True)
    
    st.markdown("""
    **分析说明**: 
    按年度汇总分析黄金价格在每年的表现，包括开盘价、收盘价、年涨跌幅等指标
    """)
    
    yearly = yearly_analysis(df)
    st.dataframe(yearly, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📊 年度涨跌幅柱状图")
    
    st.markdown("""
    **图表说明**:
    - **正收益(绿色)**: 该年度价格上涨
    - **负收益(红色)**: 该年度价格下跌
    - 大多数年份获得正收益，体现黄金的避险属性
    """)
    
    yearly_growth = yearly['Year_Return'].dropna()
    colors = ['#00B894' if x > 0 else '#FF7675' for x in yearly_growth.values]
    fig = px.bar(x=yearly_growth.index, y=yearly_growth.values, 
                color=colors,
                labels={'x': '年份', 'y': '涨跌幅 (%)'},
                title="各年度涨跌幅 (%)")
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📈 近10年价格走势对比")
    
    st.markdown("""
    **图表说明**: 
    将近10年的价格走势放在同一图表中，方便对比各年的价格水平和波动特征
    """)
    
    fig = go.Figure()
    colors_10 = ['#FFD700', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', 
                '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE']
    for i, year in enumerate(yearly.index[-10:]):
        year_data = df[df['Year'] == year]
        if len(year_data) > 0:
            fig.add_trace(go.Scatter(
                x=list(range(len(year_data))), 
                y=year_data['Close'].values.tolist(), 
                mode='lines', 
                name=str(year),
                line=dict(color=colors_10[i])
            ))
    fig.update_layout(
        xaxis_title="年度内交易日序号",
        yaxis_title="价格 (美元/盎司)",
        title="近10年价格走势对比"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 💡 年度分析要点")
    
    st.success("""
    **1. 最佳表现年份**:
    - 2007年、2011年、2020年涨幅最大，均为全球金融危机或突发事件年份
    - 体现黄金的避险需求
    
    **2. 负收益年份**:
    - 较少，主要出现在价格大幅上涨后的回调期
    
    **3. 长期趋势**:
    - 几乎所有年份总体呈正收益
    - 适合作为资产配置的重要组成部分
    """)

elif page == "📆 月度模式":
    st.markdown('<p class="section-header">📆 月度模式分析 - 季节性规律</p>', unsafe_allow_html=True)
    
    st.markdown("""
    **分析目标**: 
    探索黄金价格是否存在月份规律，帮助把握季节性投资机会
    """)
    
    monthly = monthly_pattern(df)
    
    st.markdown("### 📊 各月份统计")
    st.dataframe(monthly, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📈 月份平均价格对比")
    
    st.markdown("""
    **图表说明**:
    - 横轴为月份(1-12月)
    - 纵轴为该月平均收盘价
    - 颜色越深表示价格越高
    """)
    
    fig = px.bar(monthly, x=monthly.index, y='Monthly_Avg', 
                color='Monthly_Avg', 
                color_continuous_scale='oranges',
                labels={'x': '月份', 'Monthly_Avg': '均价 (美元/盎司)'},
                title="各月平均价格")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📆 周模式分析 - 哪一天交易最好？")
    
    weekly = weekly_pattern(df)
    st.dataframe(weekly, use_container_width=True)
    
    st.markdown("""
    **分析结论**: 
    周一到周五的平均价格差异不大，说明黄金市场没有明显的"周一效应"或"周五效应"
    """)
    
    fig_week = px.bar(weekly, x='index', y='Avg_Close',
                      color='Avg_Close',
                      color_continuous_scale='RdYlGn',
                      labels={'index': '星期', 'Avg_Close': '平均收盘价'},
                      title="各工作日平均价格")
    st.plotly_chart(fig_week, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 💡 月度规律要点")
    
    st.info("""
    **1. 月份规律**:
    - 3-4月和9-10月波动相对较大
    - 与季末和年末机构调仓有关
    
    **2. 周规律**:
    - 工作日之间差异不明显
    - 不存在显著的日内效应
    
    **3. 投资提示**:
    - 季节性规律仅作为参考
    - 不应作为主要投资决策依据
    """)

elif page == "📊 涨跌分析":
    st.markdown('<p class="section-header">📊 涨跌分析 - 上涨与下跌</p>', unsafe_allow_html=True)
    
    up_down = up_down_analysis(df)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("📈 上涨天数", f"{up_down['上涨天数']:,} 天")
    with col2:
        st.metric("📉 下跌天数", f"{up_down['下跌天数']:,} 天")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("上涨占比", up_down['上涨占比'])
    with col2:
        st.metric("下跌占比", up_down['下跌占比'])
    
    st.markdown("---")
    st.markdown("### 📊 涨跌分布饼图")
    
    fig_pie = px.pie(
        names=['上涨', '下跌'], 
        values=[up_down['上涨天数'], up_down['下跌天数']],
        title='上涨 vs 下跌分布',
        color_discrete_sequence=['#00B894', '#FF7675']
    )
    st.plotly_chart(fig_pie, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📐 趋势分析")
    
    trend = trend_analysis(df).dropna()
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("上涨趋势天数", f"{trend.get('上涨趋势', 0):,}")
    with col2:
        st.metric("下跌趋势天数", f"{trend.get('下跌趋势', 0):,}")
    
    st.markdown("""
    **趋势定义**: 
    - 收盘价站上20日均线 = 上涨趋势
    - 收盘价跌破20日均线 = 下跌趋势
    """)
    
    st.markdown("---")
    st.markdown("### 💡 涨跌分析要点")
    
    st.success("""
    **1. 整体表现**:
    - 上涨天数略多于下跌天数（约53% vs 47%）
    - 黄金市场整体偏多头
    
    **2. 趋势特征**:
    - 大部分时间处于上涨趋势
    - 趋势一旦形成往往会持续一段时间
    
    **3. 投资提示**:
    - 顺势而为是相对安全的策略
    - 避免逆势抄底摸顶
    """)

elif page == "⚡ 极端波动":
    st.markdown('<p class="section-header">⚡ 极端波动分析 - 大涨大跌的日子</p>', unsafe_allow_html=True)
    
    st.markdown("""
    **分析目标**: 
    识别历史上波动最剧烈的交易日，分析其背后的可能原因
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🔼 涨幅最大的10天")
        top_gains, _ = extreme_days(df)
        gains_display = top_gains.copy()
        gains_display['Date'] = gains_display['Date'].dt.strftime('%Y-%m-%d')
        gains_display['Daily_Return'] = gains_display['Daily_Return'].round(2)
        st.dataframe(gains_display, use_container_width=True)
    
    with col2:
        st.markdown("### 🔽 跌幅最大的10天")
        _, top_losses = extreme_days(df)
        losses_display = top_losses.copy()
        losses_display['Date'] = losses_display['Date'].dt.strftime('%Y-%m-%d')
        losses_display['Daily_Return'] = losses_display['Daily_Return'].round(2)
        st.dataframe(losses_display, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📊 极端收益分布")
    
    returns_clean = df.dropna(subset=['Daily_Return'])
    fig = px.scatter(
        returns_clean, 
        x='Date', 
        y='Daily_Return',
        title='日收益率分布',
        labels={'Daily_Return': '收益率 (%)', 'Date': '日期'},
        color='Daily_Return',
        color_continuous_scale='RdYlGn'
    )
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 💡 极端波动原因分析")
    
    st.warning("""
    **通常引起极端波动的原因**:
    
    1. **地缘政治事件**
       - 战争爆发、地区冲突
       - 国际制裁
    
    2. **重大经济数据**
       - 美联储利率决议
       - 非农就业数据
       - GDP数据
    
    3. **货币政策变化**
       - 央行加息/降息
       - 量化宽松政策
    
    4. **突发事件**
       - 疫情爆发
       - 金融危机
    
    ---
    **重要提示**: 极端波动日往往伴随着重要事件，是市场对信息的快速反应
    """)

elif page == "📐 技术指标":
    st.markdown('<p class="section-header">📐 技术指标分析 - 交易参考</p>', unsafe_allow_html=True)
    
    st.markdown("""
    **技术指标说明**: 
    移动平均线是最常用的技术分析工具，可以帮助判断趋势和寻找交易信号
    """)
    
    recent = df.tail(300).copy()
    
    st.markdown("### 📈 移动平均线")
    
    st.markdown("""
    **指标说明**:
    - MA5 (5日均线): 短期趋势线，对价格敏感
    - MA20 (20日均线): 中期趋势线
    - MA60 (60日均线): 长期趋势线
    
    **使用方法**:
    - 金叉 (短期上穿长期): 买入信号
    - 死叉 (短期下穿长期): 卖出信号
    """)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=recent['Date'], y=recent['Close'], 
                           mode='lines', name='收盘价', 
                           line=dict(color='#FFD700', width=2)))
    fig.add_trace(go.Scatter(x=recent['Date'], y=recent['MA5'], 
                           mode='lines', name='MA5', 
                           line=dict(color='#FF6B6B', width=1, dash='dot')))
    fig.add_trace(go.Scatter(x=recent['Date'], y=recent['MA20'], 
                           mode='lines', name='MA20', 
                           line=dict(color='#4ECDC4', width=1, dash='dash')))
    fig.add_trace(go.Scatter(x=recent['Date'], y=recent['MA60'], 
                           mode='lines', name='MA60', 
                           line=dict(color='#45B7D1', width=2)))
    fig.update_layout(
        xaxis_title="日期",
        yaxis_title="价格 (美元/盎司)",
        title="移动平均线",
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 20日波动率")
        st.markdown("""
        **说明**: 波动率反映价格波动程度
        - 高波动: 市场不确定性大
        - 低波动: 市场可能蓄势待发
        """)
        recent_vol = recent.dropna(subset=['Volatility'])
        fig_vol = px.line(recent_vol, x='Date', y='Volatility', 
                      title="20日波动率",
                      labels={'Volatility': '波动率 (%)'},
                      color_discrete_sequence=['#96CEB4'])
        st.plotly_chart(fig_vol, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 ATR平均真实波幅")
        st.markdown("""
        **说明**: ATR衡量价格的实际波动范围
        - ATR高: 价格波动剧烈
        - ATR低: 价格波动平缓
        """)
        recent_atr = recent.dropna(subset=['ATR'])
        fig_atr = px.line(recent_atr, x='Date', y='ATR', 
                      title="14日ATR",
                      labels={'ATR': 'ATR值'},
                      color_discrete_sequence=['#FFEAA7'])
        st.plotly_chart(fig_atr, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 💡 技术指标使用要点")
    
    st.info("""
    **1. 移动平均线**:
    - 适用于趋势判断
    - 均线多头排列: 上涨趋势
    - 均线空头排列: 下跌趋势
    
    **2. 波动率**:
    - 波动率极端高/低可能预示转折
    - 可以结合RSI等超买超卖指标
    
    **3. 注意事项**:
    - 技术指标仅供参考，不保证准确
    - 应结合基本面分析
    - 设置止损控制风险
    """)

st.markdown("---")
st.markdown("""
### 📝 项目说明
本项目对2004-2025年黄金价格历史数据进行全面分析，包括价格趋势、涨跌规律、极端波动等技术分析。
- **数据来源**: MT4交易平台
- **分析周期**: 21年
- **数据条数**: 5,391条

---
*本分析仅供学习参考，不构成任何投资建议*
""")