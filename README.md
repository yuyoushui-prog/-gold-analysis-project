# Gold Price Analysis Project

[English Docs](./README.md) | [中文文档](./README_CN.md)

## Project Overview

This is a comprehensive gold price (XAU/USD) historical data analysis system, covering 21 years of daily price data from 2004-2025, with interactive Web visualization.

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Last Updated](https://img.shields.io/badge/Last%20Updated-2025--06-orange)

## Features

- **21 Years Historical Data**: 5,391 trading days (2004-2025)
- **Multi-dimensional Analysis**: Price trend, yearly performance, monthly patterns, up/down analysis, extreme volatility
- **Technical Indicators**: Moving averages (MA5/10/20/60/120), Volatility, ATR
- **Interactive Web Dashboard**: Built with Streamlit

## Tech Stack

| Tech | Usage |
|------|-------|
| Python 3.8+ | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| Streamlit | Web Framework |
| Plotly | Interactive Visualization |

## Quick Start

### Installation

```bash
# Clone project
git clone https://github.com/your-username/gold-analysis-project.git
cd gold-analysis-project

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows
# or source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### Run

```bash
streamlit run app.py
```

Open http://localhost:8501 in browser.

## Project Structure

```
gold_analysis_project/
├── app.py              # Streamlit main app
├── analysis.py        # Data analysis module
├── README.md          # English documentation
├── README_CN.md      # Chinese documentation
├── LICENSE          # MIT License
├── CHANGELOG.md      # Change log
├── CONTRIBUTING.md   # Contributing guide
├── requirements.txt # Python dependencies
├── .gitignore       # Git ignore config
└── XAU_1d_data.csv # Gold price data
```

## Key Findings

- Gold price increased from ~$400 (2004) to ~$3,300 (2025)
- 21-year return >700%, CAGR ~10%
- Best years: 2007 (+29.93%), 2011 (+29.51%), 2020 (+24.55%)

## Internship Value

This project demonstrates:

1. **Data Processing**: Pandas for large-scale financial data
2. **Analysis**: Time series analysis, statistics
3. **Visualization**: Plotly interactive charts, Streamlit web development
4. **Financial Knowledge**: Gold market analysis, risk management

## License

MIT License - See [LICENSE](./LICENSE)

---

⭐ If helpful, please star!