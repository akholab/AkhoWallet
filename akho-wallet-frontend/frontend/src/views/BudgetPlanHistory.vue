<template>
  <div class="budget-plan-history-container">
    <h2>Budget Plan History</h2>
    <div v-if="loading">Loading...</div>
    <div v-if="error" class="error-message">{{ error }}</div>
    <div v-if="plans.length === 0 && !loading">No budget plans recorded yet.</div>
    <div v-for="plan in plans" :key="plan.id" class="plan-card">
      <div class="plan-header">
        <strong>Date:</strong>
        <input type="date" v-model="plan.date" :readonly="!plan.editing" />
        <span class="plan-income">
          <strong>Income:</strong>
          <input type="number" v-model.number="plan.income" min="0" step="0.01" :readonly="!plan.editing" />
        </span>
        <span class="plan-total"><strong>Total Ratio:</strong> {{ plan.total_ratio }}%</span>
        <span class="plan-total"><strong>Total Amount:</strong> {{ formatAmount(plan.total_amount) }}</span>
        <button v-if="!plan.editing" @click="editPlan(plan)">Edit</button>
        <button v-if="plan.editing" @click="savePlan(plan)">Save</button>
        <button v-if="plan.editing" @click="cancelEdit(plan)">Cancel</button>
        <button @click="deletePlan(plan)" class="delete-btn">Delete</button>
      </div>
      <table class="plan-table">
        <thead>
          <tr>
            <th>Category</th>
            <th>Ratio (%)</th>
            <th>Amount</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="entry in plan.entries" :key="entry.id">
            <td>{{ entry.budget_name }}</td>
            <td>
              <input type="number" v-model.number="entry.ratio" min="0" max="100" step="0.01" :readonly="!plan.editing" @input="updateEntryAmount(plan, entry)" />
            </td>
            <td>{{ formatAmount(entry.amount) }}</td>
          </tr>
        </tbody>
      </table>
      <apexchart v-if="plan.entries.length" type="pie" height="250" :options="pieOptions(plan)" :series="pieSeries(plan)" />
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import budgetPlanService from '@/services/budgetPlan'
import VueApexCharts from 'vue3-apexcharts'

export default {
  name: 'BudgetPlanHistory',
  components: { apexchart: VueApexCharts },
  setup () {
    const plans = ref([])
    const loading = ref(true)
    const error = ref('')

    const formatAmount = (amt) => {
      return Number(amt).toLocaleString(undefined, { style: 'currency', currency: 'USD' })
    }

    const fetchPlans = async () => {
      loading.value = true
      try {
        plans.value = (await budgetPlanService.getPlans()).map(p => ({ ...p, editing: false }))
      } catch (err) {
        error.value = err.detail || 'Failed to load plans.'
      } finally {
        loading.value = false
      }
    }

    onMounted(fetchPlans)

    const editPlan = (plan) => {
      plan.editing = true
      plan._backup = JSON.parse(JSON.stringify(plan))
    }
    const cancelEdit = (plan) => {
      Object.assign(plan, plan._backup)
      plan.editing = false
    }
    const savePlan = async (plan) => {
      try {
        plan.entries.forEach(e => { e.amount = ((plan.income * e.ratio) / 100).toFixed(2) })
        await budgetPlanService.updatePlan(plan.id, {
          date: plan.date,
          income: plan.income,
          entries: plan.entries.map(e => ({ budget: e.budget, ratio: e.ratio, amount: e.amount }))
        })
        plan.editing = false
        await fetchPlans()
      } catch (err) {
        error.value = err.detail || 'Failed to update plan.'
      }
    }
    const deletePlan = async (plan) => {
      if (!confirm('Delete this plan?')) return
      try {
        await budgetPlanService.deletePlan(plan.id)
        await fetchPlans()
      } catch (err) {
        error.value = err.detail || 'Failed to delete plan.'
      }
    }
    const updateEntryAmount = (plan, entry) => {
      entry.amount = ((plan.income * entry.ratio) / 100).toFixed(2)
    }
    const pieOptions = (plan) => ({
      labels: plan.entries.map(e => e.budget_name),
      legend: { position: 'bottom' },
      title: { text: 'Category Breakdown' }
    })
    const pieSeries = (plan) => plan.entries.map(e => Number(e.amount))

    return {
      plans,
      loading,
      error,
      formatAmount,
      editPlan,
      cancelEdit,
      savePlan,
      deletePlan,
      updateEntryAmount,
      pieOptions,
      pieSeries
    }
  }
}
</script>

<style scoped>
.budget-plan-history-container {
  max-width: 900px;
  margin: 2rem auto;
  background: #fff;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.budget-plan-history-container h2 {
  text-align: center;
  margin-bottom: 2rem;
}
.plan-card {
  margin-bottom: 2rem;
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 1rem;
  background: #fafbfc;
}
.plan-header {
  display: flex;
  flex-wrap: wrap;
  gap: 2rem;
  align-items: center;
  margin-bottom: 1rem;
}
.plan-income, .plan-total {
  margin-left: 1rem;
}
.plan-table {
  width: 100%;
  border-collapse: collapse;
}
.plan-table th, .plan-table td {
  border: 1px solid #eee;
  padding: 0.5rem 0.75rem;
  text-align: center;
}
.error-message {
  color: #dc3545;
  background: #f8d7da;
  border: 1px solid #f5c6cb;
  padding: 0.75rem;
  border-radius: 4px;
  margin-bottom: 1rem;
}
button {
  margin-left: 0.5rem;
  padding: 0.3rem 1rem;
  border-radius: 4px;
  border: none;
  background: #007bff;
  color: #fff;
  cursor: pointer;
  font-size: 1rem;
  transition: background 0.2s;
}
button.delete-btn {
  background: #dc3545;
}
button:disabled {
  background: #6c757d;
  cursor: not-allowed;
}
</style>
