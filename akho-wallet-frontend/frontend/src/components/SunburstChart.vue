<template>
  <div ref="chart" style="width: 100%; height: 400px;"></div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'SunburstChart',
  props: {
    data: {
      type: Array,
      required: true
    }
  },
  mounted () {
    this.chart = echarts.init(this.$refs.chart)
    this.renderChart()
  },
  beforeUnmount () {
    if (this.chart) {
      this.chart.dispose()
    }
  },
  watch: {
    data: {
      handler () {
        this.renderChart()
      },
      deep: true
    }
  },
  methods: {
    renderChart () {
      this.chart.setOption({
        series: [{
          type: 'sunburst',
          data: this.data,
          radius: [0, '90%'],
          label: {
            rotate: 'radial',
            formatter: params => {
              // Show name and percent (rounded to 1 decimal)
              if (params.data && params.data.value && params.treePathInfo) {
                // Find root value for percent calculation
                let rootValue = params.treePathInfo[0].value
                if (!rootValue) {
                  // fallback: sum all top-level values
                  rootValue = params.treePathInfo[0].children
                    ? params.treePathInfo[0].children.reduce((sum, c) => sum + c.value, 0)
                    : 100
                }
                const percent = ((params.value / rootValue) * 100).toFixed(1)
                return `${params.name}\n${percent}%`
              }
              return params.name
            }
          },
          levels: [
            {}, // Level 0 (center, usually empty)
            {
              r0: 0,
              r: '70%', // Parent (main) ring
              itemStyle: { borderWidth: 2 }
            },
            {
              r0: '70%',
              r: '90%', // Child (outer) ring, only 20% of the radius
              itemStyle: { borderWidth: 2 }
            }
          ]
        }]
      })
    }
  }
}
</script>
