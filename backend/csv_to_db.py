import sqlite3
import pandas as pd
import os

def import_custom_csv():
    # 文件路径配置
    csv_file = 'btc_data.csv'
    db_file = 'btc_prices.db'

    # 1. 检查文件是否存在
    if not os.path.exists(csv_file):
        print(f"❌ 错误：在 backend 文件夹下找不到 {csv_file}")
        print("请确保你已将文件重命名为 btc_data.csv 并放在正确位置。")
        return

    print(f"🚀 正在解析 {csv_file} ...")

    try:
        # 2. 读取 CSV 文件
        # 我们只需要 Date 和 Close 列
        df = pd.read_csv(csv_file)
        
        # 3. 数据清洗与格式化
        # 将 Date 列转换为标准 YYYY-MM-DD 格式
        df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')
        
        # 提取日期和收盘价
        # 映射关系：Date -> date, Close -> price_usd
        records = df[['Date', 'Close']].values.tolist()

        # 4. 写入数据库
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()

        # 使用 REPLACE INTO 确保如果日期重复则更新价格
        cursor.executemany(
            "REPLACE INTO btc_daily_prices (date, price_usd) VALUES (?, ?)", 
            records
        )

        conn.commit()
        conn.close()

        print(f"✅ 成功！已将 {len(records)} 天的真实行情注入数据库。")
        print(f"📅 覆盖范围：{df['Date'].min()} 到 {df['Date'].max()}")

    except Exception as e:
        print(f"❌ 导入失败，原因：{e}")
        print("💡 提示：请检查 CSV 文件的表头拼写是否完全匹配 (Date, Close)。")

if __name__ == '__main__':
    import_custom_csv()