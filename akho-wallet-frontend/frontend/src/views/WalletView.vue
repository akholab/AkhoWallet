<template>
  <div class="container-fluid">
    <!-- Page Heading -->
    <div class="d-sm-flex align-items-center justify-content-between mb-4">
      <h1 class="h3 mb-0 text-gray-800">Wallet</h1>
      <div class="d-flex align-items-center">
         <div class="mr-3 d-flex align-items-center">
           <label class="mr-2 mb-0 text-muted small">Show Inactive Accounts:</label>
           <el-switch
             v-model="showInactiveAccounts"
             size="small"
           />
         </div>
        <button class="btn btn-primary" @click="showCreateDialog = true">
          <i class="fas fa-plus fa-sm text-white-50"></i>
          Add Bank Account
        </button>
      </div>
    </div>

    <!-- Summary Cards -->
    <div class="row mb-4" v-if="summary">
      <div class="col-xl-3 col-md-6 mb-4">
        <div class="card border-left-primary shadow h-100 py-2">
          <div class="card-body">
            <div class="row no-gutters align-items-center">
              <div class="col mr-2">
                <div class="text-xs font-weight-bold text-primary text-uppercase mb-1">
                  Total Accounts
                </div>
                <div class="h5 mb-0 font-weight-bold text-gray-800">
                  {{ summary.total_accounts }}
                </div>
              </div>
              <div class="col-auto">
                <i class="fas fa-wallet fa-2x text-gray-300"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-xl-3 col-md-6 mb-4">
        <div class="card border-left-success shadow h-100 py-2">
          <div class="card-body">
            <div class="row no-gutters align-items-center">
              <div class="col mr-2">
                <div class="text-xs font-weight-bold text-success text-uppercase mb-1">
                  Total Balance
                </div>
                <div class="h5 mb-0 font-weight-bold text-gray-800">
                  <div v-if="getSummaryDisplay.breakdown.length === 0" class="text-muted">
                    No active accounts
                  </div>
                  <div v-else-if="!getSummaryDisplay.hasMultipleCurrencies">
                    <!-- Single currency display -->
                    <div v-for="item in getSummaryDisplay.breakdown" :key="item.currency">
                      {{ item.symbol }} {{ formatCurrency(item.total) }}
                      <small class="text-muted d-block">
                        {{ item.currency }} ({{ item.count }} account{{ item.count > 1 ? 's' : '' }})
                      </small>
                    </div>
                  </div>
                  <div v-else>
                    <!-- Multiple currencies display -->
                    <div v-for="item in getSummaryDisplay.breakdown" :key="item.currency" class="mb-1">
                      {{ item.symbol }} {{ formatCurrency(item.total) }}
                      <small class="text-muted">({{ item.currency }})</small>
                    </div>
                    <small class="text-muted d-block mt-2">
                      {{ getSummaryDisplay.totalAccounts }} accounts across {{ getSummaryDisplay.breakdown.length }} currencies
                    </small>
                  </div>
                </div>
              </div>
              <div class="col-auto">
                <i class="fas fa-dollar-sign fa-2x text-gray-300"></i>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Banks Table -->
    <div class="card shadow mb-4">
      <div class="card-header py-3">
        <h6 class="m-0 font-weight-bold text-primary">Bank Accounts</h6>
      </div>
      <div class="card-body">
        <div v-if="loading" class="text-center">
          <div class="spinner-border" role="status">
            <span class="sr-only">Loading...</span>
          </div>
        </div>
        
        <div v-else-if="banks.length === 0" class="text-center py-4">
          <i class="fas fa-wallet fa-3x text-gray-300 mb-3"></i>
          <p class="text-gray-500">No bank accounts found. Add your first account to get started!</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-bordered" width="100%" cellspacing="0">
            <thead>
              <tr>
                <th @click="sortBy('account_name')" class="sortable-header">
                  Account Name
                  <i class="fas fa-sort" v-if="sortField !== 'account_name'"></i>
                  <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                  <i class="fas fa-sort-down" v-else></i>
                </th>
                <th @click="sortBy('bank_name')" class="sortable-header">
                  Bank Name
                  <i class="fas fa-sort" v-if="sortField !== 'bank_name'"></i>
                  <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                  <i class="fas fa-sort-down" v-else></i>
                </th>
                <th @click="sortBy('account_type')" class="sortable-header">
                  Type
                  <i class="fas fa-sort" v-if="sortField !== 'account_type'"></i>
                  <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                  <i class="fas fa-sort-down" v-else></i>
                </th>
                <th @click="sortBy('account_number')" class="sortable-header">
                  Account Number
                  <i class="fas fa-sort" v-if="sortField !== 'account_number'"></i>
                  <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                  <i class="fas fa-sort-down" v-else></i>
                </th>
                <th @click="sortBy('balance')" class="sortable-header">
                  Balance
                  <i class="fas fa-sort" v-if="sortField !== 'balance'"></i>
                  <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                  <i class="fas fa-sort-down" v-else></i>
                </th>
                 <th @click="sortBy('is_active')" class="sortable-header">
                   Status
                   <i class="fas fa-sort" v-if="sortField !== 'is_active'"></i>
                   <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                   <i class="fas fa-sort-down" v-else></i>
                 </th>
                 <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="bank in sortedBanks" :key="bank.id" :data-bank-id="bank.id">
                <!-- Account Name -->
                <td @dblclick="startEdit(bank, 'account_name')" class="editable-cell">
                  <input 
                    v-if="editingBankAccount && editingBankAccount.id === bank.id && editingField === 'account_name'"
                    v-model="editingBankAccount.account_name"
                    @blur="saveEdit(bank)"
                    @keyup.enter="saveEdit(bank)"
                    @keyup.escape="cancelEdit()"
                    class="form-control form-control-sm"
                  />
                  <span v-else>
                    <i v-if="bank.account_type === 'credit'" class="fas fa-credit-card text-primary mr-2"></i>
                    {{ bank.account_name }}
                  </span>
                </td>
                
                <!-- Bank Name -->
                <td @dblclick="startEdit(bank, 'bank')" class="editable-cell">
                  <div v-if="editingBankAccount && editingBankAccount.id === bank.id && editingField === 'bank'" class="d-flex align-items-center">
                    <el-select 
                      v-model="editingBankAccount.bank" 
                      placeholder="Select a bank" 
                      style="width: 100%; margin-right: 5px;"
                    >
                      <el-option 
                        v-for="availableBank in availableBanks" 
                        :key="availableBank.id" 
                        :label="availableBank.name"
                        :value="availableBank.id"
                      >
                        <div class="d-flex justify-content-between align-items-center">
                          <span>{{ availableBank.name }}</span>
                          <el-button 
                            type="danger" 
                            size="small" 
                            @click.stop="handleDeleteBankFromDropdown(availableBank)"
                            title="Delete Bank"
                            class="ml-2"
                          >
                            <i class="fas fa-trash"></i>
                          </el-button>
                        </div>
                      </el-option>
                    </el-select>
                    <el-button type="success" size="small" @click.stop="saveEdit(bank)" title="Save Bank Selection">
                      <i class="fas fa-check"></i>
                    </el-button>
                    <el-button type="primary" size="small" @click.stop="handleAddBankClick" title="Add New Bank">
                      <i class="fas fa-plus"></i>
                    </el-button>
                    <el-button type="info" size="small" @click.stop="handleEditBankClick" title="Edit Selected Bank" v-if="editingBankAccount.bank">
                      <i class="fas fa-edit"></i>
                    </el-button>
                  </div>
                  <span v-else>{{ bank.bank_name }}</span>
                </td>
                
                <!-- Account Type -->
                <td @dblclick="startEdit(bank, 'account_type')" class="editable-cell">
                  <select 
                    v-if="editingBankAccount && editingBankAccount.id === bank.id && editingField === 'account_type'"
                    v-model="editingBankAccount.account_type"
                    @blur="saveEdit(bank)"
                    class="form-control form-control-sm"
                  >
                    <option value="checking">Checking</option>
                    <option value="savings">Savings</option>
                    <option value="credit">Credit Card</option>
                    <option value="investment">Investment</option>
                    <option value="other">Other</option>
                  </select>
                  <span v-else class="badge badge-info">{{ getAccountTypeLabel(bank.account_type) }}</span>
                </td>
                
                <!-- Account Number -->
                <td @dblclick="startEdit(bank, 'account_number')" class="editable-cell">
                  <input 
                    v-if="editingBankAccount && editingBankAccount.id === bank.id && editingField === 'account_number'"
                    v-model="editingBankAccount.account_number"
                    @blur="saveEdit(bank)"
                    @keyup.enter="saveEdit(bank)"
                    @keyup.escape="cancelEdit()"
                    class="form-control form-control-sm"
                  />
                  <span v-else>{{ bank.masked_account_number }}</span>
                </td>
                
                 <!-- Balance -->
                 <td class="font-weight-bold" :class="bank.is_active ? (bank.balance >= 0 ? 'text-success' : 'text-danger') : 'text-muted'">
                   <div v-if="editingBankAccount && editingBankAccount.id === bank.id && editingField === 'currency'" class="d-flex align-items-center">
                     <select 
                       v-model="editingBankAccount.currency"
                       @blur="saveEdit(bank)"
                       class="form-control form-control-sm mr-2" 
                       style="width: 80px;"
                     >
                       <option value="USD">USD</option>
                       <option value="EUR">EUR</option>
                       <option value="GBP">GBP</option>
                       <option value="IRR">IRR</option>
                       <option value="IRT">IRT</option>
                     </select>
                     <span>{{ formatCurrency(bank.balance) }}</span>
                   </div>
                   <div v-else-if="editingBankAccount && editingBankAccount.id === bank.id && editingField === 'balance'" class="d-flex align-items-center">
                     <span class="mr-1" style="min-width: 20px;">{{ getCurrencySymbol(bank.currency) }}</span>
                     <input 
                       v-model.number="editingBankAccount.balance"
                       type="number"
                       step="0.01"
                       @blur="saveEdit(bank)"
                       @keyup.enter="saveEdit(bank)"
                       @keyup.escape="cancelEdit()"
                       class="form-control form-control-sm"
                     />
                   </div>
                   <div v-else class="d-flex align-items-center">
                     <span @dblclick="startEdit(bank, 'currency')" class="currency-symbol mr-1" style="cursor: pointer; min-width: 20px;">{{ getCurrencySymbol(bank.currency) }}</span>
                     <span @dblclick="startEdit(bank, 'balance')" class="balance-value" style="cursor: pointer;">{{ formatCurrency(bank.balance) }}</span>
                   </div>
                 </td>
                
                 <!-- Status -->
                 <td @dblclick="toggleStatus(bank)" class="editable-cell">
                   <span class="badge" :class="bank.is_active ? 'badge-success' : 'badge-secondary'">
                     {{ bank.is_active ? 'Active' : 'Inactive' }}
                   </span>
                 </td>
                 
                 <!-- Actions -->
                <td>
                  <button class="btn btn-sm btn-danger" @click="deleteBank(bank.id)">
                    <i class="fas fa-trash"></i>
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Create/Edit Bank Account Dialog -->
    <el-dialog
      v-model="showCreateDialog"
      width="700px"
      :close-on-click-modal="false"
      :close-on-press-escape="false"
      @close="resetForm"
      class="akho-modal"
      :show-close="false"
    >
      <template #header="{ close, titleId, titleClass }">
        <div class="akho-modal-header">
          <div class="akho-modal-header-content">
            <i class="fas fa-wallet akho-modal-header-icon"></i>
            <h4 :id="titleId" :class="titleClass">
              {{ editingBank ? 'Edit Bank Account' : 'Add New Bank Account' }}
            </h4>
          </div>
          <el-button 
            type="danger" 
            circle 
            size="small" 
            @click="close"
            class="akho-modal-close-button"
          >
            <i class="fas fa-times"></i>
          </el-button>
        </div>
      </template>

      <div class="akho-modal-content" style="contain: layout;">
        <el-form 
          :model="bankForm" 
          :rules="bankRules" 
          ref="bankFormRef" 
          label-width="140px"
          label-position="left"
          size="default"
          class="akho-form"
          style="contain: layout;"
        >
          <!-- Bank Selection Section -->
          <div class="akho-form-section">
            <div class="akho-section-header">
              <i class="fas fa-university akho-section-icon"></i>
              <h5 class="akho-section-title">Bank Information</h5>
            </div>
            
            <el-form-item label="Bank" prop="bank" class="bank-selection-item">
              <div class="bank-selection-container">
                <el-select 
                  v-model="bankForm.bank" 
                  placeholder="Select a bank" 
                  class="bank-select"
                  filterable
                  clearable
                  :teleported="true"
                  :popper-options="{
                    modifiers: [
                      {
                        name: 'preventOverflow',
                        options: {
                          boundary: 'viewport'
                        }
                      }
                    ]
                  }"
                >
                  <el-option 
                    v-for="bank in availableBanks" 
                    :key="bank.id" 
                    :label="bank.name"
                    :value="bank.id"
                  >
                    <div class="bank-option">
                      <i class="fas fa-university bank-option-icon"></i>
                      <span class="bank-option-name">{{ bank.name }}</span>
                      <el-button 
                        type="danger" 
                        size="small" 
                        circle
                        @click.stop="handleDeleteBankFromDropdown(bank)"
                        title="Delete Bank"
                        class="bank-delete-btn"
                      >
                        <i class="fas fa-trash"></i>
                      </el-button>
                    </div>
                  </el-option>
                  <el-option v-if="availableBanks.length === 0" disabled>
                    <div class="no-banks-option">
                      <i class="fas fa-exclamation-triangle"></i>
                      No banks available - click "Add Bank" to create one
                    </div>
                  </el-option>
                </el-select>
                
                <div class="bank-actions">
                  <el-button 
                    type="primary" 
                    @click="showBankDialog = true" 
                    class="add-bank-btn"
                  >
                    <i class="fas fa-plus"></i>
                    Add Bank
                  </el-button>
                  <el-button 
                    v-if="bankForm.bank" 
                    type="info" 
                    @click="handleEditBankClick" 
                    title="Edit Selected Bank"
                    class="edit-bank-btn"
                  >
                    <i class="fas fa-edit"></i>
                    Edit
                  </el-button>
                </div>
              </div>
            </el-form-item>
          </div>

          <!-- Account Details Section -->
          <div class="akho-form-section">
            <div class="akho-section-header">
              <i class="fas fa-credit-card akho-section-icon"></i>
              <h5 class="akho-section-title">Account Details</h5>
            </div>
            
            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="Account Name" prop="account_name">
                  <el-input 
                    v-model="bankForm.account_name" 
                    placeholder="e.g., My Checking Account"
                    clearable
                  />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="Account Type" prop="account_type">
                  <el-select 
                    v-model="bankForm.account_type" 
                    placeholder="Select account type" 
                    style="width: 100%" 
                    clearable
                    :teleported="true"
                  >
                    <el-option label="Checking" value="checking">
                      <i class="fas fa-money-check-alt"></i> Checking
                    </el-option>
                    <el-option label="Savings" value="savings">
                      <i class="fas fa-piggy-bank"></i> Savings
                    </el-option>
                    <el-option label="Credit Card" value="credit">
                      <i class="fas fa-credit-card"></i> Credit Card
                    </el-option>
                    <el-option label="Investment" value="investment">
                      <i class="fas fa-chart-line"></i> Investment
                    </el-option>
                    <el-option label="Other" value="other">
                      <i class="fas fa-wallet"></i> Other
                    </el-option>
                  </el-select>
                </el-form-item>
              </el-col>
            </el-row>

            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="Account Number" prop="account_number">
                  <el-input 
                    v-model="bankForm.account_number" 
                    placeholder="Last 4 digits or full number"
                    clearable
                  />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="Status">
                  <div class="switch-container">
                    <el-switch 
                      v-model="bankForm.is_active" 
                      active-text="Active" 
                      inactive-text="Inactive"
                      active-color="#67C23A"
                      inactive-color="#F56C6C"
                    />
                  </div>
                </el-form-item>
              </el-col>
            </el-row>
          </div>

          <!-- Financial Information Section -->
          <div class="akho-form-section">
            <div class="akho-section-header">
              <i class="fas fa-dollar-sign akho-section-icon"></i>
              <h5 class="akho-section-title">Financial Information</h5>
            </div>
            
            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="Balance" prop="balance">
                  <el-input-number
                    v-model="bankForm.balance"
                    :precision="2"
                    :step="0.01"
                    placeholder="0.00"
                    style="width: 100%"
                    controls-position="right"
                  />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="Currency" prop="currency">
                  <el-select 
                    v-model="bankForm.currency" 
                    placeholder="Select currency" 
                    style="width: 100%"
                    :teleported="true"
                  >
                    <el-option label="USD - US Dollar" value="USD">
                      <span class="currency-option">🇺🇸 USD</span>
                    </el-option>
                    <el-option label="EUR - Euro" value="EUR">
                      <span class="currency-option">🇪🇺 EUR</span>
                    </el-option>
                    <el-option label="GBP - British Pound" value="GBP">
                      <span class="currency-option">🇬🇧 GBP</span>
                    </el-option>
                    <el-option label="IRR - Iranian Rial" value="IRR">
                      <span class="currency-option">🇮🇷 IRR</span>
                    </el-option>
                    <el-option label="IRT - Iranian Toman" value="IRT">
                      <span class="currency-option">🇮🇷 IRT</span>
                    </el-option>
                  </el-select>
                </el-form-item>
              </el-col>
            </el-row>
          </div>
        </el-form>
      </div>
      
      <template #footer>
        <div class="akho-dialog-footer">
          <el-button @click="showCreateDialog = false" size="default">
            <i class="fas fa-times"></i>
            Cancel
          </el-button>
          <el-button 
            type="primary" 
            @click="saveBank" 
            :loading="saving"
            size="default"
            class="akho-save-button"
          >
            <i class="fas fa-save" v-if="!saving"></i>
            {{ editingBank ? 'Update Account' : 'Create Account' }}
          </el-button>
        </div>
      </template>
    </el-dialog>

    <!-- Create/Edit Bank Dialog -->
    <el-dialog
      v-model="showBankDialog"
      width="500px"
      :close-on-click-modal="false"
      @close="resetBankForm"
      class="akho-modal"
      :show-close="false"
    >
      <template #header="{ close, titleId, titleClass }">
        <div class="akho-modal-header">
          <div class="akho-modal-header-content">
            <i class="fas fa-university akho-modal-header-icon"></i>
            <h4 :id="titleId" :class="titleClass">
              {{ editingBank ? 'Edit Bank' : 'Add New Bank' }}
            </h4>
          </div>
          <el-button 
            type="danger" 
            circle 
            size="small" 
            @click="close"
            class="akho-modal-close-button"
          >
            <i class="fas fa-times"></i>
          </el-button>
        </div>
      </template>

      <div class="akho-modal-content" style="contain: layout;">
        <el-form 
          :model="newBankForm" 
          :rules="bankFormRules" 
          ref="newBankFormRef" 
          label-width="120px"
          label-position="left"
          size="default"
          class="akho-form"
          style="contain: layout;"
        >
          <div class="akho-form-section">
            <div class="akho-section-header">
              <i class="fas fa-building akho-section-icon"></i>
              <h5 class="akho-section-title">Bank Information</h5>
            </div>
            
            <el-form-item label="Bank Name" prop="name">
              <el-input 
                v-model="newBankForm.name" 
                placeholder="e.g., Chase Bank"
              />
            </el-form-item>
            
            <el-form-item label="Bank Code" prop="code">
              <el-input 
                v-model="newBankForm.code" 
                placeholder="e.g., CHASE"
              />
            </el-form-item>
            
            <el-form-item label="Country" prop="country">
              <el-input 
                v-model="newBankForm.country" 
                placeholder="e.g., US"
              />
            </el-form-item>
          </div>
        </el-form>
      </div>
      
      <template #footer>
        <div class="akho-dialog-footer">
          <el-button @click="showBankDialog = false" size="default">
            <i class="fas fa-times"></i>
            Cancel
          </el-button>
          <el-button 
            type="primary" 
            @click="saveNewBank" 
            :loading="savingBank"
            size="default"
            class="akho-save-button"
          >
            <i class="fas fa-save" v-if="!savingBank"></i>
            {{ editingBank ? 'Update Bank' : 'Create Bank' }}
          </el-button>
        </div>
      </template>
    </el-dialog>
   </div>
 </template>

<script>
import { ref, reactive, onMounted, nextTick, computed, watch } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import bankService from '@/services/bank'


export default {
  name: 'WalletView',
  setup() {
    const banks = ref([])
    const availableBanks = ref([])
    const summary = ref(null)
    const loading = ref(false)
    const saving = ref(false)
    const savingBank = ref(false)
    const showCreateDialog = ref(false)
    const showBankDialog = ref(false)
    const editingBankAccount = ref(null)
    const editingBank = ref(null)
     const editingField = ref(null)
     const originalBankData = ref(null)
     const bankFormRef = ref(null)
     const newBankFormRef = ref(null)
     const sortField = ref('account_name')
     const sortDirection = ref('asc')
     const showInactiveAccounts = ref(JSON.parse(localStorage.getItem('showInactiveAccounts') || 'false'))

    const bankForm = reactive({
      bank: null,
      account_name: '',
      account_type: 'checking',
      account_number: '',
      balance: 0,
      currency: 'IRT',
      is_active: true
    })

    const newBankForm = reactive({
      name: '',
      code: '',
      country: 'Iran'
    })

    const bankRules = {
      bank: [
        { required: true, message: 'Please select a bank', trigger: 'change' }
      ],
      account_name: [
        { required: true, message: 'Please enter account name', trigger: 'blur' }
      ],
      account_type: [
        { required: true, message: 'Please select account type', trigger: 'change' }
      ],
      balance: [
        { required: true, message: 'Please enter balance', trigger: 'blur' }
      ]
    }

    const bankFormRules = {
      name: [
        { required: true, message: 'Please enter bank name', trigger: 'blur' }
      ],
      code: [
        { required: false, message: 'Bank code is optional', trigger: 'blur' }
      ],
      country: [
        { required: true, message: 'Please enter country', trigger: 'blur' }
      ]
    }

    const loadBanks = async () => {
      loading.value = true
      try {
        const [banksData, summaryData, availableBanksData] = await Promise.all([
          bankService.getBankAccounts(),
          bankService.getBankSummary(),
          bankService.getBanks()
        ])
        banks.value = banksData
        summary.value = summaryData
        availableBanks.value = availableBanksData
      } catch (error) {
        console.error('Error loading banks:', error)
        // Don't show error message if it's a 401 - the interceptor will handle redirect
        if (error.response?.status !== 401) {
          ElMessage.error('Failed to load bank accounts')
        }
      } finally {
        loading.value = false
      }
    }

    const saveBank = async () => {
      if (!bankFormRef.value) return
      
      try {
        await bankFormRef.value.validate()
        saving.value = true

        if (editingBank.value) {
          await bankService.updateBankAccount(editingBank.value.id, bankForm)
          ElMessage.success('Bank account updated successfully')
        } else {
          await bankService.createBankAccount(bankForm)
          ElMessage.success('Bank account created successfully')
        }

        showCreateDialog.value = false
        resetForm()
        await loadBanks()
      } catch (error) {
        if (error.response?.data) {
          ElMessage.error(error.response.data.detail || 'Failed to save bank account')
        } else {
          ElMessage.error('Failed to save bank account')
        }
        console.error('Error saving bank:', error)
      } finally {
        saving.value = false
      }
    }

     const startEdit = (bank, field) => {
       // Cancel any existing edit
       if (editingBankAccount.value) {
         cancelEdit()
       }
       
       editingBankAccount.value = { ...bank }
       editingField.value = field
       originalBankData.value = { ...bank }
       
       // Focus the input after Vue updates the DOM
       nextTick(() => {
         // Find the input element for this specific bank and field
         const inputSelector = `tr[data-bank-id="${bank.id}"] input, tr[data-bank-id="${bank.id}"] select`
         const activeInput = document.querySelector(inputSelector)
         if (activeInput) {
           activeInput.focus()
           if (activeInput.type === 'text' || activeInput.type === 'number') {
             activeInput.select()
           }
         }
       })
     }

     const saveEdit = async (bank) => {
       if (!editingBankAccount.value || !editingField.value) return
       
       try {
         const updateData = {
           [editingField.value]: editingBankAccount.value[editingField.value]
         }
         
         await bankService.updateBankAccount(bank.id, updateData)
         
         // Update the bank in the local array
         const bankIndex = banks.value.findIndex(b => b.id === bank.id)
         if (bankIndex !== -1) {
           banks.value[bankIndex] = { ...banks.value[bankIndex], ...updateData }
         }
         
         // Reload summary to get updated totals
         await loadBanks()
         
         ElMessage.success('Bank account updated successfully')
         cancelEdit()
       } catch (error) {
         console.error('Error updating bank:', error)
         ElMessage.error('Failed to update bank account')
         // Restore original data on error
         if (originalBankData.value) {
           const bankIndex = banks.value.findIndex(b => b.id === bank.id)
           if (bankIndex !== -1) {
             banks.value[bankIndex] = { ...originalBankData.value }
           }
         }
         cancelEdit()
       }
     }

    const cancelEdit = () => {
      editingBankAccount.value = null
      editingField.value = null
      originalBankData.value = null
    }

    const editBank = (bank) => {
      editingBank.value = bank
      Object.assign(bankForm, {
        bank: bank.bank,
        account_name: bank.account_name,
        account_type: bank.account_type,
        account_number: bank.account_number,
        balance: parseFloat(bank.balance),
        currency: bank.currency,
        is_active: bank.is_active
      })
      showCreateDialog.value = true
    }

    const deleteBank = async (bankId) => {
      try {
        await ElMessageBox.confirm(
          'Are you sure you want to delete this bank account?',
          'Confirm Delete',
          {
            confirmButtonText: 'Delete',
            cancelButtonText: 'Cancel',
            type: 'warning'
          }
        )

        await bankService.deleteBankAccount(bankId)
        ElMessage.success('Bank account deleted successfully')
        await loadBanks()
      } catch (error) {
        if (error !== 'cancel') {
          ElMessage.error('Failed to delete bank account')
          console.error('Error deleting bank:', error)
        }
      }
    }

    const resetForm = () => {
      editingBank.value = null
      Object.assign(bankForm, {
        bank: null,
        account_name: '',
        account_type: 'checking',
        account_number: '',
        balance: 0,
        currency: 'IRT',
        is_active: true
      })
      if (bankFormRef.value) {
        bankFormRef.value.resetFields()
      }
    }

    const saveNewBank = async () => {
      if (!newBankFormRef.value) return
      
      try {
        await newBankFormRef.value.validate()
        savingBank.value = true

        let response
        if (editingBank.value && editingBank.value.id) {
          // Editing existing bank
          response = await bankService.updateBank(editingBank.value.id, newBankForm)
          ElMessage.success('Bank updated successfully')
        } else {
          // Creating new bank
          response = await bankService.createBank(newBankForm)
          ElMessage.success('Bank created successfully')
        }
        
        showBankDialog.value = false
        resetBankForm()
        
        // Reload available banks
        await loadBanks()
        
        // If we're in account creation mode, select the bank
        if (showCreateDialog.value && response.id) {
          bankForm.bank = response.id
        }
        
        // If we're editing a bank account and created a new bank, select it
        if (editingBankAccount.value && response.id) {
          editingBankAccount.value.bank = response.id
        }
        
      } catch (error) {
        if (error.response?.data) {
          ElMessage.error(error.response.data.detail || 'Failed to save bank')
        } else {
          ElMessage.error('Failed to save bank')
        }
        console.error('Error saving bank:', error)
      } finally {
        savingBank.value = false
      }
    }

    const resetBankForm = () => {
      Object.assign(newBankForm, {
        name: '',
        code: '',
        country: 'Iran'
      })
      editingBank.value = null
      if (newBankFormRef.value) {
        newBankFormRef.value.resetFields()
      }
    }


    const toggleStatus = async (bank) => {
      try {
        const newStatus = !bank.is_active
        await bankService.updateBankAccount(bank.id, { is_active: newStatus })
        
        // Update the bank in the local array
        const bankIndex = banks.value.findIndex(b => b.id === bank.id)
        if (bankIndex !== -1) {
          banks.value[bankIndex].is_active = newStatus
        }
        
        ElMessage.success(`Account ${newStatus ? 'activated' : 'deactivated'} successfully`)
      } catch (error) {
        console.error('Error toggling status:', error)
        ElMessage.error('Failed to update account status')
      }
    }

    const editBankDetails = (bank) => {
      // Set the bank form to edit mode
      Object.assign(newBankForm, {
        name: bank.name,
        code: bank.code,
        country: bank.country
      })
      editingBank.value = bank
      showBankDialog.value = true
    }

    const editSelectedBank = () => {
      if (editingBankAccount.value && editingBankAccount.value.bank) {
        const selectedBank = availableBanks.value.find(bank => bank.id === editingBankAccount.value.bank)
        if (selectedBank) {
          editBankDetails(selectedBank)
        }
      }
    }

    const handleAddBankClick = () => {
      editingBank.value = null  // Clear editing state for new bank
      showBankDialog.value = true
    }

    const handleEditBankClick = () => {
      editSelectedBank()
    }

    const handleDeleteBankFromDropdown = async (bankToDelete) => {
      // Check if this bank is used by any accounts
      const accountsUsingBank = banks.value.filter(account => account.bank === bankToDelete.id)
      
      // Check if it's only used by the current account being edited
      const isOnlyUsedByCurrentAccount = accountsUsingBank.length === 1 && 
        editingBankAccount.value && 
        accountsUsingBank[0].id === editingBankAccount.value.id
      
      let confirmMessage = `Are you sure you want to delete "${bankToDelete.name}"?`
      
      if (accountsUsingBank.length > 0 && !isOnlyUsedByCurrentAccount) {
        confirmMessage += `\n\nWARNING: This bank is currently used by ${accountsUsingBank.length} account(s):\n`
        accountsUsingBank.forEach(account => {
          confirmMessage += `• ${account.account_name}\n`
        })
        confirmMessage += `\nYou must change these accounts to use a different bank before you can delete this bank.`
        
        ElMessageBox.alert(confirmMessage, 'Cannot Delete Bank', {
          confirmButtonText: 'OK',
          type: 'warning'
        })
        return
      }
      
      if (isOnlyUsedByCurrentAccount) {
        confirmMessage += `\n\nThis bank is only used by the current account. After deletion, the account will be switched to the first available bank.`
      }
      
      try {
        await ElMessageBox.confirm(
          confirmMessage,
          'Delete Bank',
          {
            confirmButtonText: 'Delete',
            cancelButtonText: 'Cancel',
            type: 'warning',
            confirmButtonClass: 'el-button--danger'
          }
        )
        
        // Delete the bank
        await bankService.deleteBank(bankToDelete.id)
        ElMessage.success('Bank deleted successfully')
        
        // Reload available banks to get updated list from backend
        await loadBanks()
        
        // Handle bank selection after deletion
        if (editingBankAccount.value && editingBankAccount.value.bank === bankToDelete.id) {
          if (isOnlyUsedByCurrentAccount && availableBanks.value.length > 0) {
            // Auto-select the first available bank
            editingBankAccount.value.bank = availableBanks.value[0].id
            ElMessage.info(`Account switched to ${availableBanks.value[0].name}`)
          } else {
            // Clear the bank selection
            editingBankAccount.value.bank = null
          }
        }
        
      } catch (error) {
        if (error !== 'cancel') {
          console.error('Error deleting bank:', error)
          ElMessage.error('Failed to delete bank')
        }
      }
    }

    const formatCurrency = (amount) => {
      return parseFloat(amount).toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
      })
    }

    const getAccountTypeLabel = (type) => {
      const labels = {
        checking: 'Checking',
        savings: 'Savings',
        credit: 'Credit Card',
        investment: 'Investment',
        other: 'Other'
      }
      return labels[type] || type
    }

    const getCurrencySymbol = (currency) => {
      const symbols = {
        'USD': '$',
        'EUR': '€',
        'GBP': '£',
        'IRR': '﷼',
        'IRT': 'تومان'
      }
      return symbols[currency] || currency
    }

    const formatCurrencyWithSymbol = (amount) => {
      // For summary, we'll use USD as default since it's the most common
      // In a real app, you might want to show the primary currency or handle mixed currencies
      return `$${formatCurrency(amount)}`
    }

    const getSummaryDisplay = computed(() => {
      if (!banks.value.length) return { breakdown: [], hasMultipleCurrencies: false }
      
      // Get active accounts
      const activeBanks = banks.value.filter(bank => bank.is_active)
      if (!activeBanks.length) return { breakdown: [], hasMultipleCurrencies: false }
      
      // Group by currency and calculate totals
      const currencyGroups = {}
      activeBanks.forEach(bank => {
        const currency = bank.currency
        if (!currencyGroups[currency]) {
          currencyGroups[currency] = {
            currency: currency,
            symbol: getCurrencySymbol(currency),
            total: 0,
            count: 0
          }
        }
        currencyGroups[currency].total += parseFloat(bank.balance)
        currencyGroups[currency].count += 1
      })
      
      // Convert to array and sort by total (descending)
      const breakdown = Object.values(currencyGroups)
        .sort((a, b) => b.total - a.total)
      
      return {
        breakdown: breakdown,
        hasMultipleCurrencies: breakdown.length > 1,
        totalAccounts: activeBanks.length
      }
    })

     const sortBy = (field) => {
       if (sortField.value === field) {
         // Toggle direction if same field
         sortDirection.value = sortDirection.value === 'asc' ? 'desc' : 'asc'
       } else {
         // New field, default to ascending
         sortField.value = field
         sortDirection.value = 'asc'
       }
     }


    const sortedBanks = computed(() => {
      if (!banks.value.length) return []
      
      // Filter banks based on showInactiveAccounts toggle
      let filteredBanks = banks.value
      if (!showInactiveAccounts.value) {
        filteredBanks = banks.value.filter(bank => bank.is_active)
      }
      
      return [...filteredBanks].sort((a, b) => {
        let aValue = a[sortField.value]
        let bValue = b[sortField.value]
        
        // Handle different data types
        if (sortField.value === 'balance') {
          aValue = parseFloat(aValue) || 0
          bValue = parseFloat(bValue) || 0
        } else if (sortField.value === 'is_active') {
          aValue = aValue ? 1 : 0
          bValue = bValue ? 1 : 0
        } else {
          // String comparison
          aValue = String(aValue || '').toLowerCase()
          bValue = String(bValue || '').toLowerCase()
        }
        
        if (aValue < bValue) {
          return sortDirection.value === 'asc' ? -1 : 1
        }
        if (aValue > bValue) {
          return sortDirection.value === 'asc' ? 1 : -1
        }
        return 0
      })
    })

     // Watch for changes in showInactiveAccounts and save to localStorage
     watch(showInactiveAccounts, (newValue) => {
       localStorage.setItem('showInactiveAccounts', JSON.stringify(newValue))
     })

     onMounted(() => {
       loadBanks()
     })

     return {
       banks,
       availableBanks,
       sortedBanks,
       summary,
       getSummaryDisplay,
       loading,
       saving,
       savingBank,
       showCreateDialog,
       showBankDialog,
       editingBankAccount,
       editingBank,
       editingField,
       sortField,
       sortDirection,
       showInactiveAccounts,
       bankForm,
       newBankForm,
       bankFormRef,
       newBankFormRef,
       bankRules,
       bankFormRules,
       loadBanks,
       saveBank,
       saveNewBank,
       resetBankForm,
       toggleStatus,
       editBankDetails,
       editSelectedBank,
       handleAddBankClick,
       handleEditBankClick,
       handleDeleteBankFromDropdown,
       startEdit,
       saveEdit,
       cancelEdit,
       editBank,
       deleteBank,
       resetForm,
       formatCurrency,
       formatCurrencyWithSymbol,
       getAccountTypeLabel,
       getCurrencySymbol,
       sortBy
     }
  }
}
</script>

<style scoped>
.card {
  border: none;
  box-shadow: 0 0.15rem 1.75rem 0 rgba(58, 59, 69, 0.15);
}

.border-left-primary {
  border-left: 0.25rem solid #4e73df !important;
}

.border-left-success {
  border-left: 0.25rem solid #1cc88a !important;
}

.badge {
  font-size: 0.75rem;
}

.table th {
  border-top: 1px solid #dee2e6;
  font-weight: 600;
  color: #5a5c69;
}

.btn-sm {
  padding: 0.25rem 0.5rem;
  font-size: 0.875rem;
}

.editable-cell {
  cursor: pointer;
  transition: background-color 0.2s ease;
}

.editable-cell:hover {
  background-color: #f8f9fa;
}

.editable-cell input,
.editable-cell select {
  border: 2px solid #007bff;
  border-radius: 4px;
}

.editable-cell input:focus,
.editable-cell select:focus {
  outline: none;
  box-shadow: 0 0 0 0.2rem rgba(0, 123, 255, 0.25);
}

.sortable-header {
  cursor: pointer;
  user-select: none;
  transition: background-color 0.2s ease;
  position: relative;
}

.sortable-header:hover {
  background-color: #f8f9fa;
}

.sortable-header i {
  margin-left: 5px;
  font-size: 0.8em;
  opacity: 0.6;
}

 .sortable-header:hover i {
   opacity: 1;
 }

 .currency-symbol {
   transition: background-color 0.2s ease;
   padding: 2px 4px;
   border-radius: 3px;
 }

 .currency-symbol:hover {
   background-color: #e3f2fd;
 }

 .balance-value {
   transition: background-color 0.2s ease;
   padding: 2px 4px;
   border-radius: 3px;
 }

 .balance-value:hover {
   background-color: #e8f5e8;
 }

 /* Bank select styling */
 .bank-select .el-input__inner {
   min-width: 200px;
   width: 100%;
 }

 .bank-select .el-input {
   width: 100%;
 }

 /* Make buttons thinner and square */
 .el-button--small {
   padding: 4px 8px !important;
   min-width: 28px !important;
   height: 28px !important;
   border-radius: 4px !important;
 }

 .el-button--small .el-icon {
   font-size: 12px !important;
 }

 /* Bank Account Dialog Styles */
 .bank-account-dialog .el-dialog__header {
   padding: 0;
   border-bottom: 1px solid #e4e7ed;
 }

 .bank-account-dialog .el-dialog__body {
   padding: 0;
 }

 .bank-account-dialog .el-dialog__footer {
   padding: 12px 20px;
   border-top: 1px solid #e4e7ed;
   background-color: #fafafa;
 }

 .dialog-header {
   display: flex;
   justify-content: space-between;
   align-items: center;
   padding: 12px 20px;
   background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
   color: white;
 }

 .header-content {
   display: flex;
   align-items: center;
   gap: 12px;
 }

 .header-icon {
   font-size: 20px;
   color: white;
 }

 .dialog-header h4 {
   margin: 0;
   color: white;
   font-weight: 600;
 }

 .close-button {
   background-color: rgba(255, 255, 255, 0.2) !important;
   border: 1px solid rgba(255, 255, 255, 0.3) !important;
   color: white !important;
 }

 .close-button:hover {
   background-color: rgba(255, 255, 255, 0.3) !important;
 }

 .dialog-content {
   padding: 12px;
   max-height: none;
   overflow: hidden;
 }

 .form-section {
   margin-bottom: 12px;
   border: 1px solid #e4e7ed;
   border-radius: 8px;
   padding: 12px;
   background-color: #fafbfc;
   box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
 }

 .section-header {
   display: flex;
   align-items: center;
   gap: 8px;
   margin-bottom: 12px;
   padding-bottom: 6px;
   border-bottom: 2px solid #e4e7ed;
 }

 .section-icon {
   font-size: 16px;
   color: #409eff;
 }

 .section-title {
   margin: 0;
   color: #303133;
   font-weight: 600;
   font-size: 16px;
 }

.bank-selection-container {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.bank-select {
  width: 100%;
}

/* Force proper text alignment in bank select */
.bank-select .el-input__wrapper {
  padding: 0;
  height: 32px;
  min-height: 32px;
  display: flex;
  align-items: center;
}

.bank-select .el-input__inner {
  padding: 8px 12px;
  height: 32px;
  line-height: 1.2;
  font-size: 14px;
  color: #303133;
  background: transparent;
  border: none;
  outline: none;
  display: flex;
  align-items: center;
  box-sizing: border-box;
  margin: 0;
}

/* Fix selected value positioning in bank select */
.bank-select .el-input__inner > span {
  line-height: 1.2;
  display: flex;
  align-items: center;
  height: 100%;
}

.bank-select .el-input__inner::placeholder {
  color: #c0c4cc;
  font-size: 14px;
  line-height: 1.2;
}

 .bank-option {
   display: flex;
   align-items: center;
   gap: 8px;
   padding: 8px 0;
 }

 .bank-option-icon {
   color: #409eff;
   font-size: 14px;
 }

 .bank-option-name {
   flex: 1;
   font-weight: 500;
 }

 .bank-delete-btn {
   margin-left: auto;
   opacity: 0.7;
 }

 .bank-delete-btn:hover {
   opacity: 1;
 }

 .no-banks-option {
   display: flex;
   align-items: center;
   gap: 8px;
   color: #909399;
   font-style: italic;
 }

 .bank-actions {
   display: flex;
   gap: 8px;
   flex-wrap: wrap;
   margin-top: 8px;
 }

 .add-bank-btn, .edit-bank-btn {
   flex: 1;
   min-width: 120px;
   height: 32px;
 }

 .currency-option {
   display: flex;
   align-items: center;
   gap: 8px;
   font-size: 14px;
 }

 .dialog-footer {
   display: flex;
   justify-content: flex-end;
   gap: 12px;
 }

 .save-button {
   min-width: 140px;
 }

 /* Bank Dialog Styles */
 .bank-dialog .el-dialog__header {
   padding: 0;
   border-bottom: 1px solid #e4e7ed;
 }

 .bank-dialog .el-dialog__body {
   padding: 0;
 }

 .bank-dialog .el-dialog__footer {
   padding: 12px 20px;
   border-top: 1px solid #e4e7ed;
   background-color: #fafafa;
 }

 /* Form Item Enhancements */
 .bank-form .el-form-item {
   margin-bottom: 12px;
 }

 .bank-form .el-form-item__label {
   font-weight: 600;
   color: #606266;
   line-height: 1.5;
 }

/* Removed conflicting CSS rules - now using design system */

 .bank-form .el-row {
   margin: 0 -10px;
 }

 .bank-form .el-col {
   padding: 0 10px;
 }

 /* Switch Enhancements */
 .switch-container {
   display: flex;
   align-items: center;
   height: 28px;
 }

 .bank-form .el-switch__label {
   font-weight: 500;
 }

 /* Responsive Design */
 @media (max-width: 768px) {
   .bank-account-dialog .el-dialog {
     width: 95% !important;
     margin: 0 auto;
   }
   
   .bank-dialog .el-dialog {
     width: 95% !important;
     margin: 0 auto;
   }
   
   .dialog-content {
     padding: 16px;
     max-height: 60vh;
   }
   
   .form-section {
     padding: 16px;
     margin-bottom: 16px;
   }
   
   .bank-actions {
     flex-direction: column;
     gap: 8px;
   }
   
   .add-bank-btn, .edit-bank-btn {
     width: 100%;
     height: 40px;
   }
   
   .bank-form .el-row {
     margin: 0;
   }
   
   .bank-form .el-col {
     padding: 0;
     margin-bottom: 16px;
   }
 }

 /* Animation Enhancements */
 .bank-account-dialog .el-dialog {
   animation: dialogFadeIn 0.3s ease-out;
 }

 .bank-dialog .el-dialog {
   animation: dialogFadeIn 0.3s ease-out;
 }

 @keyframes dialogFadeIn {
   from {
     opacity: 0;
     transform: scale(0.9) translateY(-20px);
   }
   to {
     opacity: 1;
     transform: scale(1) translateY(0);
   }
 }

 .form-section {
   animation: sectionSlideIn 0.4s ease-out;
 }

 @keyframes sectionSlideIn {
   from {
     opacity: 0;
     transform: translateY(10px);
   }
   to {
     opacity: 1;
     transform: translateY(0);
   }
 }
 </style>
