<template>
  <div class="min-h-screen bg-slate-50 text-slate-800 font-sans p-6">
    <div class="max-w-7xl mx-auto flex flex-col md:flex-row gap-6">
      
      <div class="w-full md:w-1/3 bg-white p-6 rounded-2xl shadow-sm border border-slate-100 flex flex-col">
        <h1 class="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-indigo-500 mb-6">
          BTC 定投回测系统
        </h1>
        
        <div class="space-y-4">
          <div class="flex items-center justify-between border-b pb-2">
            <h2 class="text-base font-bold text-slate-700">🎯 策略 A (基准)</h2>
          </div>
          <div class="flex gap-4">
            <div class="flex-1">
              <label class="block text-xs font-medium text-slate-500 mb-1">开始日期</label>
              <input type="date" v-model="form.strategyA.startDate" class="w-full border border-slate-200 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 outline-none text-sm" />
            </div>
            <div class="flex-1">
              <label class="block text-xs font-medium text-slate-500 mb-1">结束日期</label>
              <input type="date" v-model="form.strategyA.endDate" class="w-full border border-slate-200 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 outline-none text-sm" />
            </div>
          </div>
          
          <div class="flex gap-4">
            <div class="flex-1">
              <label class="block text-xs font-medium text-slate-500 mb-1">频率</label>
              <div class="flex gap-1">
                <select v-model="form.strategyA.frequency" class="flex-1 border border-slate-200 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 outline-none bg-white text-sm">
                  <option value="DAILY">每日</option>
                  <option value="WEEKLY">每周</option>
                  <option value="MONTHLY">每月</option>
                </select>
                <select v-if="form.strategyA.frequency === 'WEEKLY'" v-model="form.strategyA.dayOfWeek" class="w-16 border border-slate-200 rounded-lg p-1 text-xs outline-none bg-white">
                  <option :value="0">周一</option><option :value="1">周二</option><option :value="2">周三</option><option :value="3">周四</option><option :value="4">周五</option><option :value="5">周六</option><option :value="6">周日</option>
                </select>
                <input v-if="form.strategyA.frequency === 'MONTHLY'" type="number" min="1" max="31" v-model="form.strategyA.dayOfWeek" class="w-12 border border-slate-200 rounded-lg p-1 text-xs outline-none text-center" />
              </div>
            </div>
            <div class="w-24">
              <label class="block text-xs font-medium text-slate-500 mb-1">金额($)</label>
              <input type="number" v-model="form.strategyA.amount" class="w-full border border-slate-200 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 outline-none text-sm" />
            </div>
          </div>
        </div>

        <div class="my-6 flex items-center bg-slate-50 p-3 rounded-lg border border-slate-100 cursor-pointer" @click="form.enableStrategyB = !form.enableStrategyB">
          <input type="checkbox" v-model="form.enableStrategyB" class="w-4 h-4 text-indigo-600 rounded border-gray-300 pointer-events-none">
          <span class="ml-2 text-sm font-bold text-indigo-600 select-none">🆚 开启策略 B 对比测算</span>
        </div>

        <div v-show="form.enableStrategyB" class="space-y-4 bg-indigo-50/50 p-4 rounded-xl border border-indigo-100 mb-4 transition-all">
          <h2 class="text-base font-bold text-indigo-700 border-b border-indigo-100 pb-2">🚀 策略 B (对比)</h2>
          <div class="flex gap-4">
            <div class="flex-1">
              <label class="block text-xs font-medium text-indigo-400 mb-1">开始日期</label>
              <input type="date" v-model="form.strategyB.startDate" class="w-full border border-indigo-200 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500 outline-none text-sm bg-white" />
            </div>
            <div class="flex-1">
              <label class="block text-xs font-medium text-indigo-400 mb-1">结束日期</label>
              <input type="date" v-model="form.strategyB.endDate" class="w-full border border-indigo-200 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500 outline-none text-sm bg-white" />
            </div>
          </div>
          <div class="flex gap-4">
            <div class="flex-1">
              <label class="block text-xs font-medium text-indigo-400 mb-1">频率</label>
              <div class="flex gap-1">
                <select v-model="form.strategyB.frequency" class="flex-1 border border-indigo-200 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500 outline-none bg-white text-sm">
                  <option value="DAILY">每日</option>
                  <option value="WEEKLY">每周</option>
                  <option value="MONTHLY">每月</option>
                </select>
                <select v-if="form.strategyB.frequency === 'WEEKLY'" v-model="form.strategyB.dayOfWeek" class="w-16 border border-indigo-200 rounded-lg p-1 text-xs outline-none bg-white">
                  <option :value="0">周一</option><option :value="1">周二</option><option :value="2">周三</option><option :value="3">周四</option><option :value="4">周五</option><option :value="5">周六</option><option :value="6">周日</option>
                </select>
                <input v-if="form.strategyB.frequency === 'MONTHLY'" type="number" min="1" max="31" v-model="form.strategyB.dayOfWeek" class="w-12 border border-indigo-200 rounded-lg p-1 text-xs outline-none text-center" />
              </div>
            </div>
            <div class="w-24">
              <label class="block text-xs font-medium text-indigo-400 mb-1">金额($)</label>
              <input type="number" v-model="form.strategyB.amount" class="w-full border border-indigo-200 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500 outline-none text-sm bg-white" />
            </div>
          </div>
        </div>

        <div class="flex-grow"></div>

        <button 
          @click="calculate" 
          :disabled="loading"
          class="w-full mt-2 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-bold py-3 px-4 rounded-xl shadow-md transition-all flex justify-center items-center gap-2">
          <span v-if="loading">计算中...</span>
          <span v-else>立即测算</span>
        </button>
      </div>

      <div class="w-full md:w-2/3 flex flex-col gap-6">
        
        <div v-if="summary" class="grid grid-cols-2 md:grid-cols-5 gap-3">
          <div class="bg-white p-4 rounded-2xl shadow-sm border border-slate-100 flex flex-col items-center justify-center">
            <span class="text-xs text-slate-500 mb-1">总投入本金</span>
            <span class="text-xl font-bold text-slate-800">${{ summary.totalInvested.toLocaleString() }}</span>
          </div>
          
          <div class="bg-blue-50 p-4 rounded-2xl shadow-sm border border-blue-100 flex flex-col items-center justify-center">
            <span class="text-xs text-blue-600 mb-1 font-bold">定投最终价值</span>
            <span class="text-xl font-bold text-blue-700">${{ summary.finalValue.toLocaleString() }}</span>
            <span :class="summary.roiPercentage >= 0 ? 'text-green-500' : 'text-red-500'" class="text-sm font-bold mt-1">
              ROI: {{ summary.roiPercentage }}%
            </span>
          </div>

          <div class="bg-amber-50 p-4 rounded-2xl shadow-sm border border-amber-100 flex flex-col items-center justify-center">
            <span class="text-xs text-amber-600 mb-1 font-bold">同期梭哈价值</span>
            <span class="text-xl font-bold text-amber-700">${{ formatNumber(lumpSumValue) }}</span>
            <span :class="lumpSumROI >= 0 ? 'text-green-500' : 'text-red-500'" class="text-sm font-bold mt-1">
              ROI: {{ lumpSumROI }}%
            </span>
          </div>

          <div class="bg-white p-4 rounded-2xl shadow-sm border border-slate-100 flex flex-col items-center justify-center">
            <span class="text-xs text-slate-500 mb-1">持仓均价</span>
            <span class="text-xl font-bold text-slate-800">${{ summary.averageCost.toLocaleString() }}</span>
          </div>

          <div class="bg-slate-800 p-4 rounded-2xl shadow-sm flex flex-col items-center justify-center text-white">
            <span class="text-xs text-slate-400 mb-1">策略对比结论</span>
            <span class="text-sm font-bold">
              {{ summary.finalValue > lumpSumValue ? '✅ 定投更稳' : '🚀 梭哈更赚' }}
            </span>
          </div>
        </div>

        <div v-else class="flex-1 bg-white rounded-2xl shadow-sm border border-slate-100 flex items-center justify-center min-h-[400px]">
          <div class="text-center text-slate-400">
            <svg class="w-16 h-16 mx-auto mb-4 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
            </svg>
            <p>点击左侧“立即测算”生成回测图表</p>
            <p class="text-xs mt-2">提示：目前数据库中仅存有 2024-01-01 至 2024-01-03 的测试数据</p>
          </div>
        </div>

        <div class="flex flex-col gap-6" :class="{ 'hidden': !summary }">
          <div class="bg-white p-4 rounded-2xl shadow-sm border border-slate-100">
            <h3 class="text-sm font-bold text-slate-700 mb-2">定投 资产净值走势 vs 累计投入</h3>
            <div ref="chartAreaRef" class="w-full h-[300px]"></div>
          </div>
          <div class="bg-white p-4 rounded-2xl shadow-sm border border-slate-100">
            <h3 class="text-sm font-bold text-slate-700 mb-2">定投 收益率动态走势 (ROI)</h3>
            <div ref="chartRoiRef" class="w-full h-[250px]"></div>
          </div>
        </div>

      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, reactive, nextTick, onMounted, onUnmounted } from 'vue'
import * as echarts from 'echarts'

// 表单状态
// 表单状态 (升级双策略版)
const form = reactive({
  strategyA: {
    startDate: "2024-01-01",
    endDate: "2024-01-03",
    frequency: "WEEKLY",
    amount: 100,
    firstDayDeduction: true,
    dayOfWeek: 0
  },
  // 🚀 新增：策略 B 的默认数据
  strategyB: {
    startDate: "2024-01-01",
    endDate: "2024-01-03",
    frequency: "MONTHLY",
    amount: 400,
    firstDayDeduction: true,
    dayOfWeek: 1
  },
  enableStrategyB: false, // 🚀 新增：对比开关，默认关闭
  compareLumpSum: true
})

const loading = ref(false)
const summary = ref(null) // 策略A的结果
const summaryB = ref(null) // 🚀 新增：用来存放策略B的结果
const fullResponse = ref(null) // 新增：用于保存后端返回的完整数据
// --- 终极版：一次性买入 (梭哈) 计算逻辑 ---
const lumpSumValue = computed(() => {
  // 确保数据已经完全返回
  if (!summary.value || !fullResponse.value) return 0;
  
  // 明确从后端的 chartData 中读取我们刚刚加上的 prices 数组
  const pricesArray = fullResponse.value.chartData?.strategyA?.prices;

  // 如果后端还是没传过来，返回 0 并报错
  if (!pricesArray || pricesArray.length === 0) {
    console.error("❌ 致命错误：后端依然没有返回 prices 数组！");
    return 0;
  }

  // 完美拿到第一天和最后一天的真实币价
  const initialPrice = pricesArray[0];
  const finalPrice = pricesArray[pricesArray.length - 1];

  // 核心计算：总投入本金 / 首日真实价格 * 末日真实价格
  const btcAmount = summary.value.totalInvested / initialPrice;
  return btcAmount * finalPrice;
});

const lumpSumROI = computed(() => {
  if (!summary.value || summary.value.totalInvested === 0 || lumpSumValue.value === 0) return 0;
  return (((lumpSumValue.value - summary.value.totalInvested) / summary.value.totalInvested) * 100).toFixed(2);
});

// 格式化金额显示的辅助函数
const formatNumber = (num) => {
  return new Intl.NumberFormat('en-US', { maximumFractionDigits: 2 }).format(num);
};
// ------------------------------------

// 图表引用实例
const chartAreaRef = ref(null)
const chartRoiRef = ref(null)
let areaChart = null
let roiChart = null

// 调用后端 API 计算
const calculate = async () => {
  loading.value = true
  try {
    // 🚀 组装发送给后端的包裹：看开关决定要不要带上策略B
    const requestPayload = {
      strategyA: form.strategyA,
      compareLumpSum: form.compareLumpSum
    }
    if (form.enableStrategyB) {
      requestPayload.strategyB = form.strategyB
    }

    const response = await fetch('https://btc-dca-calculator-1.onrender.com/api/v1/dca/calculate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(requestPayload) // 发送组装好的包裹
    })
    
    const res = await response.json()
    if (res.status === 'success') {
      summary.value = res.data.summary.strategyA
      summaryB.value = res.data.summary.strategyB || null // 接收策略 B 的结果
      fullResponse.value = res.data 
      
      await nextTick() 
      // 👇 【关键修改】：以前只传策略 A，现在我们要把整个 chartData 大包裹传给画板
      renderCharts(res.data.chartData)
    }
// ... 后面 catch 和 finally 保持不变 ...
  } catch (error) {
    alert("请求失败，请检查后端服务是否正在运行！")
    console.error(error)
  } finally {
    loading.value = false
  }
}

// 渲染 ECharts 图表 (动态双线升级版)
const renderCharts = (chartData) => {
  const dates = chartData.dates;
  const dataA = chartData.strategyA;
  const dataB = chartData.strategyB; // 尝试获取策略 B 的数据（可能为空）

  // ==========================================
  // 1. 渲染资产净值 vs 累计投入图
  // ==========================================
  if (!areaChart) areaChart = echarts.init(chartAreaRef.value)

  // 默认先装填策略 A 的蓝色数据
  const areaSeries = [
    {
      name: '策略A 资产', type: 'line', itemStyle: { color: '#3b82f6' },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(59, 130, 246, 0.5)' }, { offset: 1, color: 'rgba(59, 130, 246, 0.05)' }
        ])
      },
      data: dataA.portfolioValue
    },
    {
      name: '策略A 投入', type: 'line', itemStyle: { color: '#94a3b8' }, lineStyle: { type: 'dashed', width: 2 },
      data: dataA.cumulativeInvestment
    }
  ];
  const areaLegend = ['策略A 资产', '策略A 投入'];

  // 如果开关打开了，把策略 B 的紫色数据追加进去！
  if (dataB) {
    areaSeries.push({
      name: '策略B 资产', type: 'line', itemStyle: { color: '#8b5cf6' }, // 紫色
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(139, 92, 246, 0.5)' }, { offset: 1, color: 'rgba(139, 92, 246, 0.05)' }
        ])
      },
      data: dataB.portfolioValue
    });
    areaSeries.push({
      name: '策略B 投入', type: 'line', itemStyle: { color: '#cbd5e1' }, lineStyle: { type: 'dashed', width: 2 },
      data: dataB.cumulativeInvestment
    });
    areaLegend.push('策略B 资产', '策略B 投入');
  }

  areaChart.setOption({
    tooltip: { trigger: 'axis' },
    legend: { data: areaLegend, top: 0, textStyle: { color: '#475569', fontWeight: 'bold' } },
    grid: { top: '15%', left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', boundaryGap: false, data: dates, axisLabel: { hideOverlap: true, color: '#64748b' } },
    yAxis: { type: 'value', splitLine: { lineStyle: { type: 'dashed', color: '#f1f5f9' } } },
    series: areaSeries
  }, true); // 注意这个 true，它是用来在单双策略切换时清空旧画布的

  // ==========================================
  // 2. 渲染 ROI 收益率动态走势
  // ==========================================
  if (!roiChart) roiChart = echarts.init(chartRoiRef.value)

  const roiSeries = [];
  const roiLegend = [];

  // 【神仙逻辑】：对比时用折线图更清晰，单策略时保留红绿柱状图
  if (dataB) {
    roiSeries.push({ name: '策略A 收益率', type: 'line', itemStyle: { color: '#3b82f6' }, showSymbol: false, data: dataA.dailyRoiSeries });
    roiSeries.push({ name: '策略B 收益率', type: 'line', itemStyle: { color: '#8b5cf6' }, showSymbol: false, data: dataB.dailyRoiSeries });
    roiLegend.push('策略A 收益率', '策略B 收益率');
  } else {
    roiSeries.push({
      name: '收益率(%)', type: 'bar',
      itemStyle: { color: (params) => params.value >= 0 ? '#22c55e' : '#ef4444' },
      data: dataA.dailyRoiSeries
    });
  }

  roiChart.setOption({
    tooltip: { trigger: 'axis', valueFormatter: (value) => value + '%' },
    legend: { data: roiLegend, top: 0, show: !!dataB }, // 单策略时隐藏图例
    grid: { top: dataB ? '15%' : '10%', left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', boundaryGap: false, data: dates, axisLabel: { hideOverlap: true, color: '#64748b' } },
    yAxis: { type: 'value', axisLabel: { formatter: '{value} %' }, splitLine: { lineStyle: { type: 'dashed', color: '#f1f5f9' } } },
    series: roiSeries
  }, true);
}

// 监听窗口大小变化，让图表自适应缩放
const resizeCharts = () => {
  if (areaChart) areaChart.resize()
  if (roiChart) roiChart.resize()
}

onMounted(() => {
  window.addEventListener('resize', resizeCharts)
})

onUnmounted(() => {
  window.removeEventListener('resize', resizeCharts)
  if (areaChart) areaChart.dispose()
  if (roiChart) roiChart.dispose()
})
</script>
