import { budgetApi } from './api'

export default {
  async getPlans () {
    const response = await budgetApi.get('budgetplans/')
    return response.data
  },
  async getPlan (id) {
    const response = await budgetApi.get(`budgetplans/${id}/`)
    return response.data
  },
  async createPlan (plan) {
    const response = await budgetApi.post('budgetplans/', plan)
    return response.data
  },
  async updatePlan (id, plan) {
    const response = await budgetApi.put(`budgetplans/${id}/`, plan)
    return response.data
  },
  async deletePlan (id) {
    await budgetApi.delete(`budgetplans/${id}/`)
  }
}
