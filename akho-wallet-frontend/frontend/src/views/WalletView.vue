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
             inline-prompt
             active-text="All"
             inactive-text="Active"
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
                <th @click="sortBy('name')" class="sortable-header">
                  Bank Name
                  <i class="fas fa-sort" v-if="sortField !== 'name'"></i>
                  <i class="fas fa-sort-up" v-else-if="sortDirection === 'asc'"></i>
                  <i class="fas fa-sort-down" v-else></i>
                </th>
                <th @click="sortBy('account_name')" class="sortable-header">
                  Account Name
                  <i class="fas fa-sort" v-if="sortField !== 'account_name'"></i>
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
                <!-- Bank Name -->
                <td @dblclick="startEdit(bank, 'name')" class="editable-cell">
                  <input 
                    v-if="editingBank && editingBank.id === bank.id && editingField === 'name'"
                    v-model="editingBank.name"
                    @blur="saveEdit(bank)"
                    @keyup.enter="saveEdit(bank)"
                    @keyup.escape="cancelEdit()"
                    class="form-control form-control-sm"
                  />
                  <span v-else>{{ bank.name }}</span>
                </td>
                
                <!-- Account Name -->
                <td @dblclick="startEdit(bank, 'account_name')" class="editable-cell">
                  <input 
                    v-if="editingBank && editingBank.id === bank.id && editingField === 'account_name'"
                    v-model="editingBank.account_name"
                    @blur="saveEdit(bank)"
                    @keyup.enter="saveEdit(bank)"
                    @keyup.escape="cancelEdit()"
                    class="form-control form-control-sm"
                  />
                  <span v-else>{{ bank.account_name }}</span>
                </td>
                
                <!-- Account Type -->
                <td @dblclick="startEdit(bank, 'account_type')" class="editable-cell">
                  <select 
                    v-if="editingBank && editingBank.id === bank.id && editingField === 'account_type'"
                    v-model="editingBank.account_type"
                    @blur="saveEdit(bank)"
                    @change="saveEdit(bank)"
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
                    v-if="editingBank && editingBank.id === bank.id && editingField === 'account_number'"
                    v-model="editingBank.account_number"
                    @blur="saveEdit(bank)"
                    @keyup.enter="saveEdit(bank)"
                    @keyup.escape="cancelEdit()"
                    class="form-control form-control-sm"
                  />
                  <span v-else>{{ bank.masked_account_number }}</span>
                </td>
                
                 <!-- Balance -->
                 <td class="font-weight-bold" :class="bank.is_active ? (bank.balance >= 0 ? 'text-success' : 'text-danger') : 'text-muted'">
                   <div v-if="editingBank && editingBank.id === bank.id && editingField === 'currency'" class="d-flex align-items-center">
                     <select 
                       v-model="editingBank.currency"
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
                   <div v-else-if="editingBank && editingBank.id === bank.id && editingField === 'balance'" class="d-flex align-items-center">
                     <span class="mr-1" style="min-width: 20px;">{{ getCurrencySymbol(bank.currency) }}</span>
                     <input 
                       v-model.number="editingBank.balance"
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
                 <td @dblclick="startEdit(bank, 'is_active')" class="editable-cell">
                   <select 
                     v-if="editingBank && editingBank.id === bank.id && editingField === 'is_active'"
                     v-model="editingBank.is_active"
                     @blur="saveEdit(bank)"
                     @change="saveEdit(bank)"
                     class="form-control form-control-sm"
                   >
                     <option :value="true">Active</option>
                     <option :value="false">Inactive</option>
                   </select>
                   <span v-else class="badge" :class="bank.is_active ? 'badge-success' : 'badge-secondary'">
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

    <!-- Create/Edit Bank Dialog -->
    <el-dialog
      :title="editingBank ? 'Edit Bank Account' : 'Add Bank Account'"
      v-model="showCreateDialog"
      width="500px"
      @close="resetForm"
    >
      <el-form :model="bankForm" :rules="bankRules" ref="bankFormRef" label-width="120px">
        <el-form-item label="Bank Name" prop="name">
          <el-input v-model="bankForm.name" placeholder="e.g., Chase Bank" />
        </el-form-item>
        
        <el-form-item label="Account Name" prop="account_name">
          <el-input v-model="bankForm.account_name" placeholder="e.g., My Checking" />
        </el-form-item>
        
        <el-form-item label="Account Type" prop="account_type">
          <el-select v-model="bankForm.account_type" placeholder="Select account type" style="width: 100%">
            <el-option label="Checking" value="checking" />
            <el-option label="Savings" value="savings" />
            <el-option label="Credit Card" value="credit" />
            <el-option label="Investment" value="investment" />
            <el-option label="Other" value="other" />
          </el-select>
        </el-form-item>
        
        <el-form-item label="Account Number" prop="account_number">
          <el-input v-model="bankForm.account_number" placeholder="Last 4 digits or full number" />
        </el-form-item>
        
        <el-form-item label="Balance" prop="balance">
          <el-input-number
            v-model="bankForm.balance"
            :precision="2"
            :step="0.01"
            placeholder="0.00"
            style="width: 100%"
          />
        </el-form-item>
        
        <el-form-item label="Currency" prop="currency">
          <el-select v-model="bankForm.currency" placeholder="Select currency" style="width: 100%">
            <el-option label="USD" value="USD" />
            <el-option label="EUR" value="EUR" />
            <el-option label="GBP" value="GBP" />
            <el-option label="IRR (Iranian Rial)" value="IRR" />
            <el-option label="IRT (Iranian Toman)" value="IRT" />
          </el-select>
        </el-form-item>
        
        <el-form-item label="Status">
          <el-switch v-model="bankForm.is_active" active-text="Active" inactive-text="Inactive" />
        </el-form-item>
      </el-form>
      
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="showCreateDialog = false">Cancel</el-button>
          <el-button type="primary" @click="saveBank" :loading="saving">
            {{ editingBank ? 'Update' : 'Create' }}
          </el-button>
        </span>
      </template>
     </el-dialog>
   </div>
 </template>

<script>
import { ref, reactive, onMounted, nextTick, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import bankService from '@/services/bank'

export default {
  name: 'WalletView',
  setup() {
    const banks = ref([])
    const summary = ref(null)
    const loading = ref(false)
    const saving = ref(false)
    const showCreateDialog = ref(false)
     const editingBank = ref(null)
     const editingField = ref(null)
     const originalBankData = ref(null)
     const bankFormRef = ref(null)
     const sortField = ref('name')
     const sortDirection = ref('asc')
     const showInactiveAccounts = ref(false)

    const bankForm = reactive({
      name: '',
      account_name: '',
      account_type: 'checking',
      account_number: '',
      balance: 0,
      currency: 'USD',
      is_active: true
    })

    const bankRules = {
      name: [
        { required: true, message: 'Please enter bank name', trigger: 'blur' }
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

    const loadBanks = async () => {
      loading.value = true
      try {
        const [banksData, summaryData] = await Promise.all([
          bankService.getBanks(),
          bankService.getBankSummary()
        ])
        banks.value = banksData
        summary.value = summaryData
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
          await bankService.updateBank(editingBank.value.id, bankForm)
          ElMessage.success('Bank account updated successfully')
        } else {
          await bankService.createBank(bankForm)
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
       if (editingBank.value) {
         cancelEdit()
       }
       
       editingBank.value = { ...bank }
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
       if (!editingBank.value || !editingField.value) return
       
       try {
         const updateData = {
           [editingField.value]: editingBank.value[editingField.value]
         }
         
         await bankService.updateBank(bank.id, updateData)
         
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
      editingBank.value = null
      editingField.value = null
      originalBankData.value = null
    }

    const editBank = (bank) => {
      editingBank.value = bank
      Object.assign(bankForm, {
        name: bank.name,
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

        await bankService.deleteBank(bankId)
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
        name: '',
        account_name: '',
        account_type: 'checking',
        account_number: '',
        balance: 0,
        currency: 'USD',
        is_active: true
      })
      if (bankFormRef.value) {
        bankFormRef.value.resetFields()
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

    onMounted(() => {
      loadBanks()
    })

     return {
       banks,
       sortedBanks,
       summary,
       getSummaryDisplay,
       loading,
       saving,
       showCreateDialog,
       editingBank,
       editingField,
       sortField,
       sortDirection,
       showInactiveAccounts,
       bankForm,
       bankFormRef,
       bankRules,
       loadBanks,
       saveBank,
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
 </style>
