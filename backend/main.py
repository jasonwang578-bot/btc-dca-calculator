from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

# 重点：把我们刚才写好的算账先生和仓库管理员请过来
from calculator import get_historical_prices, calculate_dca_strategy

# 创建一个服务员小分队
app = FastAPI(title="BTC 定投回测引擎 API")

# 告诉保安：允许大堂（前端网页）的人来后厨点单，不要阻拦 (这叫解决跨域问题 CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*", "https://btc-dca-calculator-psi.vercel.app"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# 制定菜单规范 (Pydantic)：客人点单时必须填写的选项，填错就打回
# ---------------------------------------------------------
class DCAStrategy(BaseModel):
    startDate: str
    endDate: str
    frequency: str
    amount: float
    firstDayDeduction: bool
    dayOfWeek: Optional[int] = 0

class CalculateRequest(BaseModel):
    strategyA: DCAStrategy
    strategyB: Optional[DCAStrategy] = None
    compareLumpSum: bool

# CORSMiddleware
# 核心服务窗口：接收订单并交给后厨处理
# ---------------------------------------------------------
@app.post("/api/v1/dca/calculate")
async def calculate_dca(request: CalculateRequest):
    # 1. 看看客人的单子，找出需要查价格的时间范围
    start_date = request.strategyA.startDate
    end_date = request.strategyA.endDate
    if request.strategyB: 
        start_date = min(start_date, request.strategyB.startDate)
        end_date = max(end_date, request.strategyB.endDate)

    # 2. 去仓库搬食材
    price_dict = get_historical_prices(start_date, end_date)

    # 3. 让算账先生算主菜：策略 A
    summary_A, charts_A = calculate_dca_strategy(request.strategyA.dict(), price_dict)
    
    # 准备一个空盘子装做好的菜
    response_data = {
        "summary": { "strategyA": summary_A },
        "chartData": { "dates": charts_A["dates"], "strategyA": charts_A }
    }

    # 4. 如果客人还点了配菜：策略 B，顺便也算了
    if request.strategyB:
        summary_B, charts_B = calculate_dca_strategy(request.strategyB.dict(), price_dict)
        response_data["summary"]["strategyB"] = summary_B
        response_data["chartData"]["strategyB"] = charts_B

    # 5. 【核心修复】直接把装好的 response_data 端出去！
    return {
        "status": "success",
        "data": response_data
    }

# ---------------------------------------------------------
# 启动后厨的命令
# ---------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    import os
    # 动态获取云端分配的端口，如果是在本地跑，就默认用 8000
    port = int(os.environ.get("PORT", 8000))
    # 必须用 0.0.0.0，这样外网才能访问进来
    uvicorn.run(app, host="0.0.0.0", port=port)
