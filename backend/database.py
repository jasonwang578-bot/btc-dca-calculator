import sqlite3

def init_db():
    # 连接到本地 SQLite 数据库文件（如果不存在，电脑会自动帮你创建一个）
    conn = sqlite3.connect('btc_prices.db')
    cursor = conn.cursor()
    
    # 告诉仓库：建一个叫 btc_daily_prices 的架子，用来放日期和当天的比特币价格
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS btc_daily_prices (
            date TEXT PRIMARY KEY,
            price_usd REAL NOT NULL
        )
    ''')
    
    # 准备 3 条假数据作为我们的测试“食材”
    test_data = [
        ('2024-01-01', 42000.50),
        ('2024-01-02', 43100.20),
        ('2024-01-03', 42500.80)
    ]
    
    # 把食材放上架子 (IGNORE 表示如果数据已经存在就不要重复放)
    cursor.executemany("INSERT OR IGNORE INTO btc_daily_prices VALUES (?, ?)", test_data)
    
    # 锁上仓库门，保存修改
    conn.commit()
    conn.close()
    print("太棒了！数据库初始化成功，测试数据已就绪！")

if __name__ == '__main__':
    init_db()