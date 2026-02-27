import sqlite3
import yfinance as yf
import pandas as pd

def fetch_and_store_btc_data():
    print("🚀 正在连接雅虎财经，准备下载 BTC 历史所有数据...")
    
    # 1. 呼叫雅虎财经接口 (period="max" 代表获取有史以来的所有数据！)
    btc = yf.Ticker("BTC-USD")
    hist = btc.history(period="max")
    
    if hist.empty:
        print("❌ 下载失败，请检查网络连接或稍后再试！")
        return

    # 雅虎财经最早的 BTC 数据通常从 2014 年 9 月开始
    earliest_date = hist.index.min().strftime('%Y-%m-%d')
    print(f"✅ 成功下载 {len(hist)} 条历史日线数据！")
    print(f"📅 数据起点：{earliest_date}")
    print("💾 正在将十几年来的历史注入你的本地数据库...")

    # 2. 连接我们的后厨仓库
    conn = sqlite3.connect('btc_prices.db')
    cursor = conn.cursor()

    # 3. 整理数据并批量写入
    records = []
    for date, row in hist.iterrows():
        date_str = date.strftime('%Y-%m-%d')
        price = float(row['Close']) # 我们取每天的“收盘价”作为测算基准
        records.append((date_str, price))

    # 使用 REPLACE INTO：如果遇到我们之前造假的那 3 天数据，直接用真实数据覆盖掉！
    cursor.executemany("REPLACE INTO btc_daily_prices (date, price_usd) VALUES (?, ?)", records)

    conn.commit()
    conn.close()
    
    print("🎉 灵魂注入完毕！你的数据库现在拥有了真实的 BTC 完整历史！")

if __name__ == '__main__':
    fetch_and_store_btc_data()