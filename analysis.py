import pandas as pd
import numpy as np
from datetime import datetime

def load_data(filepath):
    df = pd.read_csv(filepath, sep=';')
    df['Date'] = pd.to_datetime(df['Date'].str[:10], format='%Y.%m.%d')
    for col in ['Open', 'High', 'Low', 'Close', 'Volume']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    return df

def calculate_returns(df):
    df['Return'] = df['Close'].pct_change() * 100
    df['Log_Return'] = np.log(df['Close'] / df['Close'].shift(1)) * 100
    return df

def calculate_volatility(df):
    df['Daily_Return'] = df['Close'].pct_change() * 100
    df['Volatility'] = df['Daily_Return'].rolling(window=20).std()
    df['ATR'] = (df['High'] - df['Low']).rolling(window=14).mean()
    return df

def add_date_features(df):
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Day_of_Week'] = df['Date'].dt.dayofweek
    df['Quarter'] = df['Date'].dt.quarter
    weekday_map = {0: '周一', 1: '周二', 2: '周三', 3: '周四', 4: '周五'}
    df['Day_of_Week_Name'] = df['Day_of_Week'].map(weekday_map)
    return df

def basic_statistics(df):
    stats = {
        '数据时间范围': f"{df['Date'].min().strftime('%Y-%m-%d')} 至 {df['Date'].max().strftime('%Y-%m-%d')}",
        '总交易天数': len(df),
        '开盘价最高': df['Open'].max(),
        '开盘价最低': df['Open'].min(),
        '收盘价最高': df['Close'].max(),
        '收盘价最低': df['Close'].min(),
        '最高价': df['High'].max(),
        '最低价': df['Low'].min(),
        '平均收盘价': df['Close'].mean(),
        '收盘价标准差': df['Close'].std(),
    }
    return stats

def yearly_analysis(df):
    yearly = df.groupby('Year').agg({
        'Close': ['first', 'last', 'mean', 'std', 'min', 'max'],
        'Volume': 'mean'
    }).round(2)
    yearly.columns = ['Start_Price', 'End_Price', 'Avg_Price', 'Std_Price', 'Low_Price', 'High_Price', 'Avg_Volume']
    yearly['Year_Return'] = ((yearly['End_Price'] - yearly['Start_Price']) / yearly['Start_Price'] * 100).round(2)
    return yearly

def monthly_pattern(df):
    monthly = df.groupby('Month')['Close'].agg(['mean', 'std', 'count']).round(2)
    monthly.columns = ['Monthly_Avg', 'Monthly_Std', 'Trade_Days']
    return monthly

def weekly_pattern(df):
    weekly = df.groupby('Day_of_Week')['Close'].agg(['mean', 'std']).round(2)
    weekly.columns = ['Avg_Close', 'Std']
    weekly.index = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
    weekly = weekly.reset_index()
    return weekly

def up_down_analysis(df):
    df['Direction'] = np.where(df['Close'] > df['Open'], '上涨', '下跌')
    direction_stats = df['Direction'].value_counts()
    up_days = direction_stats.get('上涨', 0)
    down_days = direction_stats.get('下跌', 0)
    total = up_days + down_days
    return {
        '上涨天数': up_days,
        '下跌天数': down_days,
        '上涨占比': f"{up_days/total*100:.1f}%",
        '下跌占比': f"{down_days/total*100:.1f}%"
    }

def extreme_days(df):
    df['Daily_Return'] = df['Close'].pct_change() * 100
    top_gains = df.nlargest(10, 'Daily_Return')[['Date', 'Close', 'Daily_Return', 'Volume']]
    top_losses = df.nsmallest(10, 'Daily_Return')[['Date', 'Close', 'Daily_Return', 'Volume']]
    return top_gains, top_losses

def moving_averages(df):
    df['MA5'] = df['Close'].rolling(window=5).mean()
    df['MA10'] = df['Close'].rolling(window=10).mean()
    df['MA20'] = df['Close'].rolling(window=20).mean()
    df['MA60'] = df['Close'].rolling(window=60).mean()
    df['MA120'] = df['Close'].rolling(window=120).mean()
    return df

def trend_analysis(df):
    df['MA20'] = df['Close'].rolling(window=20).mean()
    df['Trend'] = np.where(df['Close'] > df['MA20'], '上涨趋势', '下跌趋势')
    trend_stats = df['Trend'].value_counts()
    return trend_stats

def process_data(filepath):
    df = load_data(filepath)
    df = calculate_returns(df)
    df = calculate_volatility(df)
    df = add_date_features(df)
    df = moving_averages(df)
    return df