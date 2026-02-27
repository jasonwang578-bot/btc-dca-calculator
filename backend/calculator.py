import sqlite3
from datetime import datetime, timedelta
import calendar

# 技能 1：去仓库拿食材（获取历史价格）
def get_historical_prices(start_date: str, end_date: str):
    """从本地 SQLite 数据库获取指定时间段内的每日 BTC 价格"""
    conn = sqlite3.connect('btc_prices.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT date, price_usd FROM btc_daily_prices 
        WHERE date >= ? AND date <= ? ORDER BY date ASC
    ''', (start_date, end_date))
    rows = cursor.fetchall()
    conn.close()
    
    # 把拿到的价格做成一个字典（就像带拼音的字典，输入日期就能查到价格）
    return {row[0]: row[1] for row in rows}

# 技能 2：判断今天该不该掏钱买（定投日判断）
def is_buy_day(current_date: datetime, frequency: str, specific_day: int, is_first_day: bool, start_date: datetime) -> bool:
    """核心逻辑：判断当天是否为触发扣款的定投日"""
    
    # 如果今天是开始第一天，且用户勾选了“首日扣款”，直接买
    if is_first_day and current_date == start_date:
        return True
        
    if frequency == 'DAILY':
        return True
        
    elif frequency == 'WEEKLY':
        # 前端传来的 specific_day 是 0(周一) 到 6(周日)
        return current_date.weekday() == specific_day
        
    elif frequency == 'MONTHLY':
        # 处理月投：找出当月最后一天（比如2月是28或29，4月是30）
        last_day_of_month = calendar.monthrange(current_date.year, current_date.month)[1]
        
        # 如果用户设定的日子（比如31号）超过了当月最大天数，就取当月最后一天
        target_day = min(specific_day, last_day_of_month)
        return current_date.day == target_day
        
    return False

# 技能 3：疯狂打算盘，结出最终账单和图表数据（回测主引擎）
def calculate_dca_strategy(strategy_params: dict, price_dict: dict):
    """执行单个定投策略的回测计算，生成汇总数据和图表时间序列"""
    start_date = datetime.strptime(strategy_params['startDate'], '%Y-%m-%d')
    end_date = datetime.strptime(strategy_params['endDate'], '%Y-%m-%d')
    frequency = strategy_params['frequency']
    amount = strategy_params['amount']
    first_day_deduction = strategy_params['firstDayDeduction']
    specific_day = strategy_params.get('dayOfWeek', 0) 

    total_invested = 0.0 # 累计投入了多少本金
    btc_accumulated = 0.0 # 累计攒了多少个比特币
    
    # 准备给前端画图用的空白画板（数据列表）
    chart_dates, cumulative_investments = [], []
    portfolio_values, average_costs, rois = [], [], []
    prices_list = []  # 👈 【新增 1】：准备一个空列表，用来装每一天的 BTC 价格

    current_date = start_date
    last_known_price = 0.0 # 用于处理节假日或数据库缺失当天价格时的平滑过渡

    # 时光机启动：从开始日期一天天往后走，直到结束日期
    while current_date <= end_date:
        date_str = current_date.strftime('%Y-%m-%d')
        price = price_dict.get(date_str)
        
        # 如果今天有价格记录，就更新最新价格；如果没有，就沿用上一天的价格
        if price is not None:
            last_known_price = price
        else:
            price = last_known_price 

        # 只要手头有价格，就开始算今天的账
        if price > 0:
            # 问技能 2：今天该买吗？
            if is_buy_day(current_date, frequency, specific_day, first_day_deduction, start_date):
                total_invested += amount
                btc_accumulated += amount / price # 模拟买入 BTC

            # 无论今天有没有买，都要算一下今天的总资产值多少钱（为了画出平滑的走势图）
            current_value = btc_accumulated * price
            avg_cost = (total_invested / btc_accumulated) if btc_accumulated > 0 else 0
            roi = ((current_value - total_invested) / total_invested * 100) if total_invested > 0 else 0

            # 把今天的计算结果记在画板上
            chart_dates.append(date_str)
            cumulative_investments.append(round(total_invested, 2))
            portfolio_values.append(round(current_value, 2))
            average_costs.append(round(avg_cost, 2))
            rois.append(round(roi, 2))
            prices_list.append(price)  # 👈 【新增 2】：把当天的真实价格装进碗里

        # 时间走到下一天
        current_date += timedelta(days=1)

    # 组装最终的大账本（Summary）和画图用的连环画（Chart Data）
    # 请确保以下每一行前面的空格数量与 while 循环对齐（通常是 4 个空格）
    summary = {
        "totalInvested": round(total_invested, 2),
        "finalValue": round(portfolio_values[-1] if portfolio_values else 0, 2),
        "roiPercentage": round(rois[-1] if rois else 0, 2),
        "averageCost": round(average_costs[-1] if average_costs else 0, 2)
    }

    chart_data = {
        "dates": chart_dates,
        "cumulativeInvestment": cumulative_investments,
        "portfolioValue": portfolio_values,
        "averageCostSeries": average_costs,
        "dailyRoiSeries": rois,
        "prices": prices_list
    }

    return summary, chart_data