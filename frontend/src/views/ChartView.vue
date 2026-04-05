<template>
  <div class="app-wrapper">
    <nav class="top-nav">
      <div class="brand">📊 成绩分析系统</div>
      <div class="action-zone">
        <span>输入作业 ID:</span>
        <input v-model.number="inputId" type="number" class="id-input" @keyup.enter="handleSearch" />
        <button class="search-btn" @click="handleSearch">刷新数据</button>
      </div>
    </nav>

    <div class="main-layout">
      <div class="header-card">
        <h2 class="hw-title">{{ homeworkTitle || '正在加载作业...' }}</h2>
        <div class="hw-badge">ID: #{{ currentId }}</div>
      </div>

      <header class="stats-row">
        <div class="stat-box">
          <label>参与人数</label>
          <div class="num">{{ rawData.length }} <span class="unit">人</span></div>
        </div>
        <div class="stat-box">
          <label>及格率</label>
          <div class="num">{{ passRate }} <span class="unit">%</span></div>
        </div>
        <div class="stat-box">
          <label>平均分</label>
          <div class="num">{{ avgScore }} <span class="unit">分</span></div>
        </div>
      </header>

      <div class="chart-grid">
        <div class="card bar-section">
          <div class="card-header">
            <span>📈 学生分数分布</span>
          </div>
          <div id="chart" class="canvas"></div>
          <div v-if="rawData.length === 0" class="empty-placeholder">
            <p>未找到该作业的成绩数据</p>
          </div>
        </div>

        <div class="card pie-section">
          <div class="card-header">
            <span>🍰 及格情况占比</span>
          </div>
          <div id="pie-chart" class="canvas"></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import * as echarts from 'echarts'
import axios from 'axios'

export default {
  name: 'ChartView',
  data() {
    return {
      inputId: 1,
      currentId: 1,
      homeworkTitle: '',
      rawData: []
    }
  },
  computed: {
    passRate() {
      if (!this.rawData.length) return 0
      const pass = this.rawData.filter(i => i.score >= 60).length
      return ((pass / this.rawData.length) * 100).toFixed(1)
    },
    avgScore() {
      if (!this.rawData.length) return 0
      const sum = this.rawData.reduce((acc, i) => acc + i.score, 0)
      return (sum / this.rawData.length).toFixed(1)
    }
  },
  mounted() {
    this.fetchAndRender()
    window.addEventListener('resize', this.handleResize)
  },
  methods: {
    handleSearch() {
      if (this.inputId > 0) {
        this.currentId = this.inputId
        this.fetchAndRender()
      }
    },
    fetchAndRender() {
      axios.get(`http://127.0.0.1:8000/homework/chart/${this.currentId}/`)
        .then(res => {
          // 后端 API 必须返回 { data: [{ name, score }], title? }
          this.rawData = Array.isArray(res.data.data) ? res.data.data : []
          this.homeworkTitle = res.data.title || `作业 #${this.currentId}`

          if (this.rawData.length > 0) {
            this.$nextTick(() => {
              this.initBarChart(this.rawData)
              this.initPieChart(this.rawData)
            })
          }
        })
        .catch(err => {
          console.error('请求失败:', err)
          this.rawData = []
          this.homeworkTitle = `未找到作业 #${this.currentId}`
        })
    },
    initBarChart(data) {
      const dom = document.getElementById('chart')
      let myChart = echarts.getInstanceByDom(dom) || echarts.init(dom)
      const names = data.map(i => i.name)
      const scores = data.map(i => i.score)

      myChart.setOption({
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: names, axisLabel: { rotate: 30 } },
        yAxis: { type: 'value', max: 100 },
        series: [{
          name: '分数',
          type: 'bar',
          data: scores,
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#1890ff' },
              { offset: 1, color: '#36cfc9' }
            ]),
            borderRadius: [5, 5, 0, 0]
          },
          label: { show: true, position: 'top', color: '#1890ff', fontWeight: 'bold' }
        }]
      })
    },
    initPieChart(data) {
      const dom = document.getElementById('pie-chart')
      let pie = echarts.getInstanceByDom(dom) || echarts.init(dom)
      const pass = data.filter(i => i.score >= 60).length
      const fail = data.length - pass

      pie.setOption({
        tooltip: { trigger: 'item' },
        legend: { bottom: '0' },
        series: [{
          type: 'pie',
          radius: ['45%', '70%'],
          itemStyle: { borderRadius: 10, borderColor: '#fff', borderWidth: 2 },
          data: [
            { value: pass, name: '及格', itemStyle: { color: '#52c41a' } },
            { value: fail, name: '不及格', itemStyle: { color: '#ff4d4f' } }
          ]
        }]
      })
    },
    handleResize() {
      const bar = echarts.getInstanceByDom(document.getElementById('chart'))
      const pie = echarts.getInstanceByDom(document.getElementById('pie-chart'))
      bar && bar.resize()
      pie && pie.resize()
    }
  },
  beforeUnmount() {
    window.removeEventListener('resize', this.handleResize)
  }
}
</script>

<style scoped>
.app-wrapper { min-height: 100vh; background-color: #f4f7f9; }
.top-nav { height: 60px; background: #001529; display: flex; align-items: center; justify-content: space-between; padding: 0 40px; color: white; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
.brand { font-size: 20px; font-weight: bold; letter-spacing: 1px; }

.id-input { width: 70px; padding: 6px; border-radius: 4px; border: none; margin: 0 10px; text-align: center; }
.search-btn { background: #1890ff; color: white; border: none; padding: 6px 18px; border-radius: 4px; cursor: pointer; transition: 0.3s; }
.search-btn:hover { background: #40a9ff; }

.main-layout { max-width: 1200px; margin: 0 auto; padding: 30px 20px; }

.header-card { text-align: center; margin-bottom: 30px; position: relative; }
.hw-title { font-size: 28px; color: #262626; margin: 0; }
.hw-badge { display: inline-block; background: #e6f7ff; color: #1890ff; padding: 4px 12px; border-radius: 20px; font-size: 14px; margin-top: 10px; font-weight: bold; }

.stats-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 30px; }
.stat-box { background: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); text-align: center; }
.stat-box label { color: #8c8c8c; font-size: 14px; display: block; margin-bottom: 8px; }
.stat-box .num { font-size: 32px; font-weight: bold; color: #262626; }
.stat-box .unit { font-size: 16px; color: #bfbfbf; margin-left: 4px; }

.chart-grid { display: grid; grid-template-columns: 1.8fr 1fr; gap: 25px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
.card-header { font-size: 16px; font-weight: bold; color: #595959; margin-bottom: 20px; display: flex; align-items: center; }
.canvas { width: 100%; height: 400px; }

.empty-placeholder { text-align: center; color: #bfbfbf; padding-top: 150px; }
</style>

