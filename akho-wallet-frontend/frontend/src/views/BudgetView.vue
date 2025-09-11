<template>
  <div class="budget-page">
    <el-container>
      <el-main>
        <el-row :gutter="20">
          <el-col :span="24">
            <el-card shadow="hover">
              <BudgetList />
            </el-card>
          </el-col>
        </el-row>


        <el-dialog v-model="showBudgetDialog" title="Create New Budget" width="500px">
          <el-form :model="budgetForm" label-width="100px">
            <el-form-item label="Name">
              <el-input v-model="budgetForm.name" placeholder="Enter budget name" />
            </el-form-item>
            <el-form-item label="Amount">
              <el-input-number v-model="budgetForm.amount" :min="0" :precision="2" style="width: 100%" />
            </el-form-item>
            <el-form-item label="Category">
              <el-select v-model="budgetForm.category" placeholder="Select category" style="width: 100%">
                <el-option label="Food & Dining" value="food" />
                <el-option label="Transportation" value="transport" />
                <el-option label="Entertainment" value="entertainment" />
                <el-option label="Shopping" value="shopping" />
                <el-option label="Utilities" value="utilities" />
              </el-select>
            </el-form-item>
          </el-form>
          <template #footer>
            <span class="dialog-footer">
              <el-button @click="showBudgetDialog = false">Cancel</el-button>
              <el-button type="primary" @click="createBudget">Create</el-button>
            </span>
          </template>
        </el-dialog>
      </el-main>
    </el-container>
  </div>
  
</template>

<script>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import BudgetList from '@/components/BudgetList.vue'

export default {
  name: 'BudgetView',
  components: { BudgetList },
  setup () {
    const showBudgetDialog = ref(false)
    const budgetForm = reactive({ name: '', amount: 0, category: '' })


    const createBudget = () => {
      ElMessage.success('Budget created successfully!')
      showBudgetDialog.value = false
      budgetForm.name = ''
      budgetForm.amount = 0
      budgetForm.category = ''
    }

    return {
      showBudgetDialog,
      budgetForm,
      createBudget
    }
  }
}
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>

