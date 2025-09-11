<template>
  <div>
    <ApexChart type="pie" :options="chartOptions" :series="series" width="380" />
  </div>
</template>

<script>
import VueApexCharts from 'vue3-apexcharts'

export default {
  name: 'BudgetPieChart',
  components: {
    ApexChart: VueApexCharts
  },
  props: {
    budgets: {
      type: Array,
      required: true
    }
  },
  computed: {
    series () {
      // Array of ratios + rest
      if (!this.budgets.length) return []
      const ratios = this.budgets.map(b => parseFloat(b.ratio))
      ratios.push(parseFloat(this.budgets[0].rest_ratio))
      return ratios
    },
    chartOptions () {
      // Array of names + 'Rest'
      return {
        labels: [
          ...this.budgets.map(b => b.name),
          'Rest'
        ],
        legend: {
          position: 'right'
        }
      }
    }
  }
}
</script>
