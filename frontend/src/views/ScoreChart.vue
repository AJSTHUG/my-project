<template>
  <div>
    <h2>📊 成绩分布</h2>
    <div ref="chart" style="width: 800px; height: 400px;"></div>
  </div>
</template>

<script>
import * as echarts from 'echarts';
import { fetchChartData } from '@/utils/api';

export default {
  name: "ScoreChart",
  props: {
    homeworkId: {
      type: Number,
      required: true
    }
  },
  mounted() {
    this.initChart();
  },
  methods: {
    initChart() {
      const chart = echarts.init(this.$refs.chart);

      fetchChartData(this.homeworkId).then(res => {
        let ranges = [0, 0, 0, 0, 0];
        res.data.forEach(item => {
          const score = item.score || 0;
          if (score < 60) ranges[0]++;
          else if (score < 70) ranges[1]++;
          else if (score < 80) ranges[2]++;
          else if (score < 90) ranges[3]++;
          else ranges[4]++;
        });

        chart.setOption({
          title: { text: '成绩分布' },
          tooltip: {},
          xAxis: { type: 'category', data: ['0-60', '60-70', '70-80', '80-90', '90-100'] },
          yAxis: { type: 'value' },
          series: [{ name: '人数', type: 'bar', data: ranges }]
        });
      });
    }
  }
}
</script>