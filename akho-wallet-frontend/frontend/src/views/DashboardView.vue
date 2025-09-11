<template>
  <div class="dashboard">
    <!-- Main Content -->
    <el-container class="dashboard-container">
      <!-- Main Content Area -->
      <el-main class="dashboard-main">
        <!-- KPIs -->
        <div class="dashboard-overview">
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
          
        </div>

        
      </el-main>
    </el-container>
    
  </div>
</template>

<script>
import {
  Wallet, PieChart, TrendCharts, Money
} from '@element-plus/icons-vue'

export default {
  name: 'DashboardView',
  setup() {
    return {
      Wallet,
      PieChart,
      TrendCharts,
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
