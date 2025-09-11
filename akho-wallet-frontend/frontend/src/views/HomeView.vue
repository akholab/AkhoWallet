<template>
  <div class="dashboard">
    

    <!-- Main Content -->
    <el-container class="dashboard-container">
      <!-- Sidebar -->
      <el-aside width="250px" class="dashboard-sidebar">
        <el-menu
          :default-active="activeMenu"
          class="sidebar-menu"
          @select="handleMenuSelect"
        >
          <el-menu-item index="dashboard">
            <el-icon><House /></el-icon>
            <span>Dashboard</span>
          </el-menu-item>
          <el-menu-item index="budgets">
            <el-icon><PieChart /></el-icon>
            <span>Budgets</span>
          </el-menu-item>
          <el-menu-item index="transactions">
            <el-icon><Document /></el-icon>
            <span>Transactions</span>
          </el-menu-item>
          <el-menu-item index="portfolio">
            <el-icon><TrendCharts /></el-icon>
            <span>Portfolio</span>
          </el-menu-item>
          <el-menu-item index="accounts">
            <el-icon><CreditCard /></el-icon>
            <span>Accounts</span>
          </el-menu-item>
        </el-menu>
      </el-aside>

      <!-- Main Content Area -->
      <el-main class="dashboard-main">
        <!-- Dashboard Overview -->
        <div v-if="activeMenu === 'dashboard'" class="dashboard-overview">
          <el-row :gutter="20">
            <el-col :span="6">
              <el-card shadow="hover" class="stat-card">
                <div class="stat-content">
                  <div class="stat-icon">
                    <el-icon size="32" color="#67C23A"><Wallet /></el-icon>
                  </div>
                  <div class="stat-info">
                    <h3>$12,450</h3>
                    <p>Total Balance</p>
                  </div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="6">
              <el-card shadow="hover" class="stat-card">
                <div class="stat-content">
                  <div class="stat-icon">
                    <el-icon size="32" color="#E6A23C"><TrendCharts /></el-icon>
                  </div>
                  <div class="stat-info">
                    <h3>$2,340</h3>
                    <p>Monthly Income</p>
                  </div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="6">
              <el-card shadow="hover" class="stat-card">
                <div class="stat-content">
                  <div class="stat-icon">
                    <el-icon size="32" color="#F56C6C"><Money /></el-icon>
                  </div>
                  <div class="stat-info">
                    <h3>$1,890</h3>
                    <p>Monthly Expenses</p>
                  </div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="6">
              <el-card shadow="hover" class="stat-card">
                <div class="stat-content">
                  <div class="stat-icon">
                    <el-icon size="32" color="#409EFF"><PieChart /></el-icon>
                  </div>
                  <div class="stat-info">
                    <h3>85%</h3>
                    <p>Budget Used</p>
                  </div>
                </div>
              </el-card>
            </el-col>
          </el-row>

          <!-- Recent Activity -->
          <el-row :gutter="20" style="margin-top: 20px;">
            <el-col :span="12">
              <el-card shadow="hover">
                <template #header>
                  <div class="card-header">
                    <span>Recent Transactions</span>
                    <el-button type="text">View All</el-button>
                  </div>
                </template>
                <el-table :data="recentTransactions" style="width: 100%">
                  <el-table-column prop="description" label="Description" />
                  <el-table-column prop="amount" label="Amount" width="100">
                    <template #default="scope">
                      <span :class="scope.row.type === 'income' ? 'income' : 'expense'">
                        {{ scope.row.type === 'income' ? '+' : '-' }}${{ scope.row.amount }}
                      </span>
                    </template>
                  </el-table-column>
                  <el-table-column prop="date" label="Date" width="100" />
                </el-table>
              </el-card>
            </el-col>
            <el-col :span="12">
              <el-card shadow="hover">
                <template #header>
                  <div class="card-header">
                    <span>Budget Overview</span>
                    <el-button type="text">View Details</el-button>
                  </div>
                </template>
                <div class="budget-overview">
                  <div v-for="budget in budgets" :key="budget.id" class="budget-item">
                    <div class="budget-info">
                      <span class="budget-name">{{ budget.name }}</span>
                      <span class="budget-amount">${{ budget.amount }}</span>
                    </div>
                    <el-progress 
                      :percentage="budget.percentage" 
                      :color="budget.color"
                      :stroke-width="8"
                    />
                  </div>
                </div>
              </el-card>
            </el-col>
          </el-row>
        </div>

        <!-- Budgets View -->
        <div v-else-if="activeMenu === 'budgets'" class="budgets-view">
          <el-card shadow="hover">
            <template #header>
              <div class="card-header">
                <span>Budget Management</span>
                <el-button type="primary" @click="showBudgetDialog = true">
                  <el-icon><Plus /></el-icon>
                  Add Budget
                </el-button>
              </div>
            </template>
            <BudgetList />
          </el-card>
        </div>

        <!-- Placeholder for other views -->
        <div v-else class="placeholder-view">
          <el-empty description="This feature is coming soon!">
            <el-button type="primary">Get Started</el-button>
          </el-empty>
        </div>
      </el-main>
    </el-container>

    <!-- Budget Dialog -->
    <el-dialog
      v-model="showBudgetDialog"
      title="Create New Budget"
      width="500px"
    >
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
  </div>
</template>

<script>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'
import { ElMessage } from 'element-plus'
import {
  Wallet, Plus, UserFilled, House, PieChart, Document, 
  TrendCharts, CreditCard, Money
} from '@element-plus/icons-vue'
import BudgetList from '@/components/BudgetList.vue'

export default {
  name: 'HomeView',
  components: {
    BudgetList
  },
  setup() {
    const router = useRouter()
    const store = useStore()
    const activeMenu = ref('dashboard')
    const showBudgetDialog = ref(false)

    const budgetForm = reactive({
      name: '',
      amount: 0,
      category: ''
    })

    const recentTransactions = ref([
      { description: 'Grocery Shopping', amount: 85.50, type: 'expense', date: '2025-08-31' },
      { description: 'Salary', amount: 2500.00, type: 'income', date: '2025-08-30' },
      { description: 'Gas Station', amount: 45.00, type: 'expense', date: '2025-08-29' },
      { description: 'Restaurant', amount: 65.00, type: 'expense', date: '2025-08-28' }
    ])

    const budgets = ref([
      { id: 1, name: 'Food & Dining', amount: 450, percentage: 75, color: '#67C23A' },
      { id: 2, name: 'Transportation', amount: 200, percentage: 60, color: '#E6A23C' },
      { id: 3, name: 'Entertainment', amount: 150, percentage: 90, color: '#F56C6C' },
      { id: 4, name: 'Shopping', amount: 300, percentage: 45, color: '#409EFF' }
    ])

    const handleMenuSelect = (index) => {
      activeMenu.value = index
    }

    const handleUserAction = (command) => {
      switch (command) {
        case 'profile':
          router.push('/profile')
          break
        case 'settings':
          ElMessage.info('Settings feature coming soon!')
          break
        case 'logout':
          store.dispatch('auth/logout')
          router.push('/login')
          break
      }
    }

    const createBudget = () => {
      // TODO: Implement budget creation
      ElMessage.success('Budget created successfully!')
      showBudgetDialog.value = false
      budgetForm.name = ''
      budgetForm.amount = 0
      budgetForm.category = ''
    }

    return {
      activeMenu,
      showBudgetDialog,
      budgetForm,
      recentTransactions,
      budgets,
      handleMenuSelect,
      handleUserAction,
      createBudget,
      Wallet,
      Plus,
      UserFilled,
      House,
      PieChart,
      Document,
      TrendCharts,
      CreditCard,
      Money
    }
  }
}
</script>

<style scoped>
.dashboard {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.dashboard-header {
  background: #fff;
  border-bottom: 1px solid #e4e7ed;
  padding: 0 20px;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 100%;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo h1 {
  margin: 0;
  font-size: 24px;
  font-weight: 600;
  color: #303133;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 15px;
}

.dashboard-container {
  flex: 1;
  background: #f5f7fa;
}

.dashboard-sidebar {
  background: #fff;
  border-right: 1px solid #e4e7ed;
}

.sidebar-menu {
  border-right: none;
}

.dashboard-main {
  padding: 20px;
}

.stat-card {
  margin-bottom: 20px;
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 15px;
}

.stat-info h3 {
  margin: 0 0 5px 0;
  font-size: 24px;
  font-weight: 600;
  color: #303133;
}

.stat-info p {
  margin: 0;
  color: #909399;
  font-size: 14px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.income {
  color: #67C23A;
  font-weight: 500;
}

.expense {
  color: #F56C6C;
  font-weight: 500;
}

.budget-overview {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.budget-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.budget-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.budget-name {
  font-weight: 500;
  color: #606266;
}

.budget-amount {
  font-weight: 600;
  color: #303133;
}

.placeholder-view {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 400px;
}

:deep(.el-header) {
  height: 60px;
  line-height: 60px;
}

:deep(.el-aside) {
  background: #fff;
}

:deep(.el-main) {
  background: #f5f7fa;
}
</style>
