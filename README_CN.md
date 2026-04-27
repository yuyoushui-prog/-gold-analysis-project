# 黄金价格数据分析项目

[English Docs](./README.md) | [中文文档](./README_CN.md)

## 项目介绍

本项目是一个专业的黄金价格历史数据分析系统，对2004-2025年共21年的黄金(XAU/USD)日线价格数据进行深度分析，提供交互式Web可视化界面。

![Python版本](https://img.shields.io/badge/Python-3.8%2B-blue)
![许可证](https://img.shields.io/badge/License-MIT-green)

## 核心特性

- **21年历史数据**：完整覆盖2004-2025年共5,391个交易日
- **多维度分析**：价格趋势、年度表现、月度规律、涨跌分析、极端波动
- **技术指标**：移动平均线(MA5/10/20/60/120)、波动率、ATR
- **交互式Web面板**：基于Streamlit的专业数据可视化

## 技术栈

- **Python 3.8+** - 编程语言
- **Pandas** - 数据处理与分析
- **NumPy** - 数值计算
- **Streamlit** - Web应用框架
- **Plotly** - 交互式数据可视化

## 快速开始

### 安装

```bash
# 克隆项目
git clone https://github.com/your-username/gold-analysis-project.git
cd gold-analysis-project

# 创建虚拟环境
python -m venv venv
venv\Scripts\activate  # Windows
# 或 source venv/bin/activate  # Linux/Mac

# 安装依赖
pip install -r requirements.txt
```

### 运行

```bash
streamlit run app.py
```

浏览器打开 http://localhost:8501

## 项目结构

```
gold_analysis_project/
├── app.py              # Streamlit主应用
├── analysis.py        # 数据分析核心模块
├── README.md          # 英文说明文档
├── README_CN.md      # 中文说明文档
├── LICENSE          # MIT许可证
├── CHANGELOG.md      # 更新日志
├── CONTRIBUTING.md   # 贡献指南
├── requirements.txt # Python依赖
├── .gitignore       # Git忽略配置
└── XAU_1d_data.csv # 黄金价格历史数据
```

## 主要发现

- 黄金价格从2004年约400美元上涨至2025年约3300美元
- 21年涨幅超过700%，年化复合收益率约10%
- 最佳年份：2007年(+29.93%)、2011年(+29.51%)、2020年(+24.55%)

## 实习价值

本项目展示了以下技能：

1. **数据处理能力**：Pandas大规模金融数据处理
2. **分析能力**：时间序列分析、统计分析
3. **可视化能力**：Plotly交互式图表、Streamlit Web开发
4. **金融知识**：黄金市场分析、风险管理基础

## 许可证

MIT License - 详见 [LICENSE](./LICENSE)

---

⭐ 如果有帮助，欢迎Star！