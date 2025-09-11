<template>
  <div class="container-fluid">
    <!-- Page Heading -->
    <div class="d-sm-flex align-items-center justify-content-between mb-4">
      <h1 class="h3 mb-0 text-gray-800">Budgets</h1>
    </div>

    <!-- Budget Breakdown Table -->
    <div class="budget-list">
      <!-- DataTales Example -->
      <div class="card shadow mb-4">
        <div class="card-header py-3">
          <h6 class="m-0 font-weight-bold text-primary">Budget Breakdown</h6>
        </div>
        <div class="card-body">
          <div class="table-responsive">
            <table class="table table-bordered" width="100%" cellspacing="0">
          <thead>
            <tr>
              <th>Name</th>
              <th style="width: 110px;">Ratio%&nbsp;</th>
              <th style="min-width: 160px">Tags</th>
              <th style="width: 120px">Amount</th>
              <th style="width: 120px">Parent</th>
              <th style="width: 60px">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(budget, idx) in editableBudgets" :key="budget.id || 'new-' + idx" class="budget-item" :class="{ 'parent-budget': isParentBudget(budget), 'child-budget': isChildBudget(budget) }">
              <td>
                <div class="budget-name-cell">
                  <span v-if="isParentBudget(budget)" class="parent-icon" title="Parent Budget">📁</span>
                  <span v-if="isChildBudget(budget)" class="child-icon" title="Child Budget">📄</span>
                  <span v-if="!budget.editingName" @click="editField(idx, 'name')" class="editable-text">{{ budget.name || 'Click to edit' }}</span>
                  <input
                    v-else
                    class="budget-name-input"
                    v-model="budget.name"
                    @blur="finishEdit(idx, 'name')"
                    @keyup.enter="finishEdit(idx, 'name')"
                    type="text"
                    :placeholder="'Name'"
                    autofocus
                  />
                </div>
              </td>
              <td>
                <div class="ratio-input-wrapper">
                  <!-- Parent budget: show ratio as read-only -->
                  <span v-if="isParentBudget(budget)" class="parent-ratio-display">
                    {{ budget.ratioStr || '0.00' }}<span class="budget-ratio">%</span>
                    <span class="read-only-indicator" title="Parent ratio is calculated from children">🔒</span>
                  </span>
                  <!-- Child budget: allow editing -->
                  <span v-else-if="!budget.editingRatio" @click="editField(idx, 'ratio')" class="editable-text">{{ budget.ratioStr || 'Click to edit' }}<span class="budget-ratio">%</span></span>
                  <input
                    v-else
                    class="budget-ratio-input"
                    :class="{ 'input-error': !isRatioValid }"
                    v-model="budget.ratioStr"
                    @input="onBudgetEdit(idx)"
                    @blur="finishEdit(idx, 'ratio')"
                    @keyup.enter="finishEdit(idx, 'ratio')"
                    type="text"
                    inputmode="decimal"
                    :placeholder="'Ratio'"
                    autofocus
                  />
                </div>
              </td>
              <td>
                <div class="tags-section">
                  <div class="tags-display">
                    <span
                      v-for="tag in budget.tags"
                      :key="tag.id || tag.name"
                      class="tag"
                      :class="'tag-color-' + getTagColorClass(tag)"
                      @click="removeTag(idx, tag)"
                      title="Click to remove"
                    >
                      {{ tag.name }}
                      <span class="tag-remove">×</span>
                    </span>
                  </div>
                  <span v-if="!budget.addingTag" class="add-tag-placeholder" @click="editField(idx, 'addTag')">Add tag...</span>
                  <input
                    v-else
                    class="tag-input"
                    v-model="budget.newTag"
                    @keyup.enter="addTag(idx); finishEdit(idx, 'addTag')"
                    @blur="finishEdit(idx, 'addTag')"
                    type="text"
                    placeholder="Add tag..."
                    style="width: 80px; margin-left: 8px;"
                    list="all-tags-list"
                    autofocus
                  />
                </div>
              </td>
              <td>
                ${{ income > 0 ? formatAmount(calculateAmount(budget.ratio)) : '0.00' }}
              </td>
              <td>
                <div class="parent-select">
                  <select v-model="budget.parent" @change="updateParent(idx)" :disabled="isParentBudget(budget)">
                    <option value="">None</option>
                    <option v-for="potentialParent in availableParents(budget)" :key="potentialParent.id" :value="potentialParent.id">{{ potentialParent.name }}</option>
                  </select>
                </div>
              </td>
              <td>
                <button class="btn btn-danger btn-circle btn-sm" @click="removeBudget(idx)" title="Remove budget" type="button">
                  <i class="fas fa-trash"></i>
                </button>
              </td>
            </tr>
            <!-- Rest row styled like other rows, uneditable -->
            <tr class="budget-item rest-item">
              <td><span class="budget-name rest-label">Rest</span></td>
              <td>
                <div class="ratio-input-wrapper">
                  <span class="rest-ratio-text" :class="{ 'error-text': !isRatioValid || restRatio < 0 }">{{ restRatio.toFixed(2) }}<span class="budget-ratio">%</span></span>
                </div>
              </td>
              <td></td>
              <td>${{ income > 0 ? formatAmount(calculateRestAmount()) : '0.00' }}</td>
              <td></td>
              <td></td>
            </tr>
            <!-- Sum row -->
            <tr class="sum-row">
              <td colspan="3" class="sum-label">Total</td>
              <td>
                <input
                  id="income"
                  :value="formattedIncome"
                  @input="onIncomeInput"
                  type="text"
                  inputmode="decimal"
                  min="0"
                  placeholder="Income"
                  class="income-input"
                  style="width: 120px;"
                />
              </td>
              <td>
                <div class="date-picker-wrapper">
                  <el-date-picker
                    v-model="planDate"
                    type="date"
                    placeholder="Select date"
                    format="MM/DD/YYYY"
                    value-format="YYYY-MM-DD"
                    :clearable="false"
                    :editable="false"
                    size="small"
                    class="custom-date-picker"
                    :disabled-date="disabledDate"
                    style="width: 100% !important; --el-date-editor-width: 100% !important;"
                    :shortcuts="dateShortcuts"
                  />
                </div>
              </td>
              <td>
                <button class="btn btn-info" @click="recordPlan" :disabled="!isRatioValid || recordingPlan || !planDate || !income" title="Record Plan">
                  <i class="fas fa-save fa-sm fa-fw"></i>
                </button>
                <span v-if="planRecordSuccess" class="plan-success ml-2">Plan recorded!</span>
                <span v-if="planRecordError" class="plan-error ml-2">{{ planRecordError }}</span>
              </td>
            </tr>
          </tbody>
        </table>
            </div>
            <!-- Action Buttons -->
            <div class="d-flex justify-content-between align-items-center mt-3">
              <button class="btn btn-primary" @click="addBudget" type="button">
                <i class="fas fa-plus fa-sm fa-fw mr-2"></i>Add Budget
              </button>
              <button
                class="btn btn-success"
                :disabled="!hasAnyChanges || saving || !isRatioValid"
                @click="saveBudgets"
              >
                <i class="fas fa-save fa-sm fa-fw mr-2"></i>
                {{ saving ? 'Saving...' : 'Save Changes' }}
              </button>
            </div>
          </div>
        </div>
        <datalist id="all-tags-list">
          <option v-for="tag in allTags" :key="tag.id" :value="tag.name" />
        </datalist>
      </div>

      <!-- Pie Chart below the table -->
      <div class="pie-chart-container" v-if="sunburstData.length">
        <div class="card shadow mb-4">
          <div class="card-header py-3">
            <h6 class="m-0 font-weight-bold text-primary">Budget Distribution</h6>
          </div>
          <div class="card-body">
            <SunburstChart :data="sunburstData" />
          </div>
        </div>
      </div>
    </div>
</template>

<script>
import { budgetApi } from '../services/api'
import budgetPlanService from '@/services/budgetPlan'
import SunburstChart from './SunburstChart.vue'

function parseNumber (val) {
  // Remove commas and parse float
  return parseFloat((val || '').toString().replace(/,/g, ''))
}

export default {
  components: { SunburstChart },
  data () {
    return {
      budgets: [],
      editableBudgets: [],
      income: 0,
      planDate: '',
      recordingPlan: false,
      planRecordSuccess: false,
      planRecordError: '',
      saving: false,
      originalBudgets: [],
      deletedBudgetIds: [],
      allTags: []
    }
  },
  computed: {
    parentBudgets () {
      return this.editableBudgets.filter(b => !b.parent)
    },
    formattedIncome () {
      return this.income
        ? this.income.toLocaleString(undefined, { maximumFractionDigits: 2, minimumFractionDigits: 0 })
        : ''
    },
    hasBudgetChanges () {
      return JSON.stringify(this.editableBudgets.map(b => ({ name: b.name, ratio: b.ratio, parent: b.parent }))) !==
        JSON.stringify(this.originalBudgets.map(b => ({ name: b.name, ratio: b.ratio, parent: b.parent }))) ||
        this.deletedBudgetIds.length > 0
    },
    hasTagChanges () {
      const tagsArr = arr => (arr || []).map(tag => tag.name).sort()
      return JSON.stringify(this.editableBudgets.map(b => ({ tags: tagsArr(b.tags) }))) !==
        JSON.stringify(this.originalBudgets.map(b => ({ tags: tagsArr(b.tags) })))
    },
    hasAnyChanges () {
      return this.hasBudgetChanges || this.hasTagChanges
    },
    sunburstData () {
      // Build hierarchical data for ECharts sunburst
      const parents = this.parentBudgets
      const data = parents.map(parent => ({
        name: parent.name,
        value: parseFloat(parent.ratio),
        children: this.editableBudgets
          .filter(child => child.parent === parent.id)
          .map(child => ({
            name: child.name,
            value: parseFloat(child.ratio)
          }))
      }))
      // Calculate rest
      const total = parents.reduce((sum, b) => sum + parseFloat(b.ratio || 0), 0)
      const rest = +(100 - total).toFixed(2)
      if (rest > 0.01) {
        data.push({
          name: 'Rest',
          value: rest,
          itemStyle: { color: '#eee' }
        })
      }
      return data
    },
    restRatio () {
      // Only sum parent budgets
      const total = this.parentBudgets.reduce((sum, b) => sum + parseFloat(b.ratio || 0), 0)
      return +(100 - total).toFixed(2)
    },
    isRatioValid () {
      const total = this.parentBudgets.reduce((sum, b) => sum + parseFloat(b.ratio || 0), 0)
      const rest = 100 - total
      return Math.abs(total + rest - 100) < 0.01 && rest >= 0
    },
    chartKey () {
      return JSON.stringify(this.editableBudgetsForChart.map(b => [b.name, b.ratio]))
    },
    // Build parent-child relationships
    parentChildMap () {
      const map = {}
      this.editableBudgets.forEach(budget => {
        if (budget.parent !== null && budget.parent !== undefined) {
          const parentId = typeof budget.parent === 'object' ? budget.parent.id : budget.parent
          if (!map[parentId]) {
            map[parentId] = []
          }
          map[parentId].push(budget)
        }
      })
      return map
    },
    dateShortcuts () {
      const today = new Date()
      const yesterday = new Date(today)
      yesterday.setDate(today.getDate() - 1)
      const lastWeek = new Date(today)
      lastWeek.setDate(today.getDate() - 7)
      const lastMonth = new Date(today)
      lastMonth.setMonth(today.getMonth() - 1)
      
      return [
        {
          text: 'Today',
          value: today
        },
        {
          text: 'Yesterday',
          value: yesterday
        },
        {
          text: 'Last Week',
          value: lastWeek
        },
        {
          text: 'Last Month',
          value: lastMonth
        }
      ]
    }
  },
  async created () {
    try {
      const response = await budgetApi.get('budgets/')
      const tagsResp = await budgetApi.get('tags/')
      this.allTags = tagsResp.data
      this.budgets = response.data.map(budget => ({
        ...budget,
        tags: (budget.tags || []).map(tagId => this.allTags.find(t => t.id === tagId)).filter(Boolean)
      }))
      this.editableBudgets = this.budgets.map(b => ({
        ...b,
        ratio: parseFloat(b.ratio),
        ratioStr: parseFloat(b.ratio).toLocaleString(undefined, { maximumFractionDigits: 2, minimumFractionDigits: 0 }),
        newTag: '',
        editingName: false,
        editingRatio: false,
        addingTag: false
      }))
      this.originalBudgets = this.editableBudgets.map(b => ({ name: b.name, ratio: b.ratio, id: b.id, tags: b.tags, parent: b.parent }))
      // Set today's date as default for plan date
      this.planDate = this.getTodayDate()
    } catch (error) {
      console.error('Error fetching budgets or tags:', error)
    }
  },
  methods: {
    calculateAmount (ratio) {
      return this.income * (parseFloat(ratio) / 100)
    },
    calculateRestAmount () {
      const totalParentRatio = this.parentBudgets.reduce((sum, b) => sum + parseFloat(b.ratio || 0), 0)
      const restRatio = 100 - totalParentRatio
      return this.income * (restRatio / 100)
    },
    formatAmount (amount) {
      return amount.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })
    },
    onIncomeInput (event) {
      const raw = event.target.value.replace(/,/g, '')
      const num = parseFloat(raw)
      this.income = isNaN(num) ? 0 : num
    },
    onBudgetEdit (idx) {
      const b = this.editableBudgets[idx]
      b.ratio = parseNumber(b.ratioStr)
      b.ratioStr = b.ratio ? b.ratio.toLocaleString(undefined, { maximumFractionDigits: 2, minimumFractionDigits: 0 }) : ''
      this.editableBudgets[idx] = { ...b }
    },
    addBudget () {
      this.editableBudgets.push({
        id: undefined,
        name: '',
        ratio: 0,
        ratioStr: '',
        tags: [],
        newTag: '',
        parent: null,
        editingName: false,
        editingRatio: false,
        addingTag: false
      })
    },
    removeBudget (idx) {
      const removed = this.editableBudgets.splice(idx, 1)[0]
      if (removed && removed.id) {
        this.deletedBudgetIds.push(removed.id)
      }
    },
    async updateBudgetTags (idx) {
      const budget = this.editableBudgets[idx]
      if (!budget.id) return
      const tagIds = []
      for (const tag of budget.tags) {
        if (tag.id) {
          tagIds.push(tag.id)
        } else {
          try {
            const tagResponse = await budgetApi.post('tags/', { name: tag.name })
            tag.id = tagResponse.data.id
            tagIds.push(tag.id)
            this.allTags.push({ id: tag.id, name: tag.name })
          } catch (error) {
            console.error('Error creating tag:', error)
          }
        }
      }
      try {
        await budgetApi.put(`budgets/${budget.id}/`, {
          id: budget.id,
          name: budget.name,
          ratio: budget.ratio,
          tags: tagIds,
          parent: budget.parent && typeof budget.parent === 'object' ? budget.parent.id : budget.parent || null
        })
        if (this.originalBudgets[idx]) {
          this.originalBudgets[idx].tags = budget.tags.map(t => ({ ...t }))
        }
      } catch (error) {
        console.error('Error updating budget tags:', error)
      }
    },
    addTag (idx) {
      const budget = this.editableBudgets[idx]
      const tagName = budget.newTag.trim()
      if (!tagName) {
        budget.newTag = ''
        return
      }
      const existingTag = this.allTags.find(tag => tag.name.toLowerCase() === tagName.toLowerCase())
      if (existingTag && !budget.tags.some(tag => tag.id === existingTag.id)) {
        budget.tags.push({ id: existingTag.id, name: existingTag.name })
        budget.newTag = ''
        this.editableBudgets[idx] = { ...budget }
        this.updateBudgetTags(idx)
        return
      }
      if (!budget.tags.some(tag => tag.name.toLowerCase() === tagName.toLowerCase())) {
        const newTag = { id: null, name: tagName }
        budget.tags.push(newTag)
        budget.newTag = ''
        this.editableBudgets[idx] = { ...budget }
        this.updateBudgetTags(idx)
      } else {
        budget.newTag = ''
      }
    },
    removeTag (idx, tagToRemove) {
      const budget = this.editableBudgets[idx]
      budget.tags = budget.tags.filter(tag => tag.id !== tagToRemove.id || tag.name !== tagToRemove.name)
      this.editableBudgets[idx] = { ...budget }
      this.updateBudgetTags(idx)
    },
    editField (idx, field) {
      const b = this.editableBudgets[idx]
      if (field === 'name') {
        this.editableBudgets[idx] = { ...b, editingName: true }
      } else if (field === 'ratio') {
        this.editableBudgets[idx] = { ...b, editingRatio: true }
      } else if (field === 'addTag') {
        this.editableBudgets[idx] = { ...b, addingTag: true }
      }
    },
    finishEdit (idx, field) {
      const b = this.editableBudgets[idx]
      if (field === 'name') {
        this.editableBudgets[idx] = { ...b, editingName: false }
      } else if (field === 'ratio') {
        this.editableBudgets[idx] = { ...b, editingRatio: false }
      } else if (field === 'addTag') {
        this.editableBudgets[idx] = { ...b, addingTag: false }
      }
    },
    isParentBudget (budget) {
      // A budget is a parent if it has children (other budgets with this budget as parent)
      const budgetId = budget.id
      if (!budgetId) return false
      return this.editableBudgets.some(otherBudget => {
        const otherParent = otherBudget.parent
        const otherParentId = typeof otherParent === 'object' ? otherParent?.id : otherParent
        return otherParentId === budgetId
      })
    },
    isChildBudget (budget) {
      // A budget is a child if it has a parent
      return budget.parent !== null && budget.parent !== undefined
    },
    // Adjust child ratios proportionally when parent ratio changes
    adjustChildRatios (parentBudget, newParentRatio) {
      const children = this.editableBudgets.filter(child => {
        const childParent = child.parent
        const childParentId = typeof childParent === 'object' ? childParent?.id : childParent
        return childParentId === parentBudget.id
      })
      if (children.length === 0) return
      const oldParentRatio = parseFloat(parentBudget.ratio) || 0
      if (oldParentRatio === 0) return
      const ratioMultiplier = newParentRatio / oldParentRatio
      children.forEach(child => {
        const oldChildRatio = parseFloat(child.ratio) || 0
        const newChildRatio = oldChildRatio * ratioMultiplier
        child.ratio = newChildRatio
        child.ratioStr = newChildRatio.toLocaleString(undefined, { maximumFractionDigits: 2, minimumFractionDigits: 0 })
      })
    },
    async saveBudgets () {
      this.saving = true
      try {
        // First, adjust child ratios for any parent budgets that changed
        this.editableBudgets.forEach(budget => {
          if (this.isParentBudget(budget)) {
            const originalBudget = this.originalBudgets.find(ob => ob.id === budget.id)
            if (originalBudget && Math.abs(parseFloat(budget.ratio) - parseFloat(originalBudget.ratio)) > 0.01) {
              this.adjustChildRatios(budget, parseFloat(budget.ratio))
            }
          }
        })
        const newBudgets = this.editableBudgets.filter(b => !b.id)
        const updatedBudgets = this.editableBudgets.filter((b, idx) => {
          if (!b.id) return false
          const nameOrRatioChanged = b.name !== this.originalBudgets[idx].name ||
                                   b.ratio !== this.originalBudgets[idx].ratio ||
                                   b.parent !== this.originalBudgets[idx].parent
          return nameOrRatioChanged
        })
        await Promise.all(newBudgets.map(async (b) => {
          return budgetApi.post('budgets/', {
            name: b.name,
            ratio: b.ratio,
            tags: (b.tags || []).filter(t => t.id).map(t => t.id),
            parent: b.parent && typeof b.parent === 'object' ? b.parent.id : b.parent || null
          })
        }))
        await Promise.all(updatedBudgets.map(async (b) => {
          return budgetApi.put(`budgets/${b.id}/`, {
            id: b.id,
            name: b.name,
            ratio: b.ratio,
            tags: (b.tags || []).filter(t => t.id).map(t => t.id),
            parent: b.parent && typeof b.parent === 'object' ? b.parent.id : b.parent || null
          })
        }))
        await Promise.all(this.deletedBudgetIds.map(id => budgetApi.delete(`budgets/${id}/`)))
        // Refresh data after save
        const response = await budgetApi.get('budgets/')
        const tagsResp = await budgetApi.get('tags/')
        this.allTags = tagsResp.data
        this.budgets = response.data.map(budget => ({
          ...budget,
          tags: (budget.tags || []).map(tagId => this.allTags.find(t => t.id === tagId)).filter(Boolean)
        }))
        this.editableBudgets = this.budgets.map(b => ({
          ...b,
          ratio: parseFloat(b.ratio),
          ratioStr: parseFloat(b.ratio).toLocaleString(undefined, { maximumFractionDigits: 2, minimumFractionDigits: 0 }),
          newTag: '',
          editingName: false,
          editingRatio: false,
          addingTag: false
        }))
        this.originalBudgets = this.editableBudgets.map(b => ({ name: b.name, ratio: b.ratio, id: b.id, tags: b.tags, parent: b.parent }))
        this.deletedBudgetIds = []
      } catch (e) {
        console.error('Save error:', e)
        alert('Failed to save changes!')
      }
      this.saving = false
    },
    async recordPlan () {
      this.planRecordSuccess = false
      this.planRecordError = ''
      this.recordingPlan = true
      try {
        // Only include budgets that are not the rest row and have a valid ratio
        const entries = this.editableBudgets
          .filter(b => b.name && b.ratio > 0)
          .map(b => ({ budget: b.id, ratio: b.ratio, amount: ((this.income * b.ratio) / 100).toFixed(2) }))
        const plan = {
          date: this.planDate,
          income: this.income,
          entries
        }
        await budgetPlanService.createPlan(plan)
        this.planRecordSuccess = true
      } catch (err) {
        this.planRecordError = err?.detail || 'Failed to record plan.'
      } finally {
        this.recordingPlan = false
        setTimeout(() => { this.planRecordSuccess = false }, 2000)
      }
    },
    getTagColorClass (tag) {
      if (!tag || !tag.name) return 'default'
      const paletteSize = 8
      let hash = 0
      for (let i = 0; i < tag.name.length; i++) {
        hash = tag.name.charCodeAt(i) + ((hash << 5) - hash)
      }
      return Math.abs(hash) % paletteSize
    },
    updateParent (idx) {
      const budget = this.editableBudgets[idx]
      // When parent changes, we don't automatically change the ratio
      // The ratio will be adjusted when the user clicks save
      this.editableBudgets[idx] = { ...budget }
    },
    availableParents (budget) {
      // Return budgets that can be parents (not children of this budget to prevent circular references)
      return this.editableBudgets.filter(potentialParent => {
        // Can't be parent of itself
        if (potentialParent.id === budget.id) return false
        // Can't be parent if this budget is already a parent of the potential parent
        if (this.isChildOf(potentialParent, budget)) return false
        return true
      })
    },
    isChildOf (childBudget, potentialParent) {
      // Check if childBudget is a descendant of potentialParent
      let current = childBudget
      while (current.parent) {
        const parentId = typeof current.parent === 'object' ? current.parent.id : current.parent
        if (parentId === potentialParent.id) return true
        current = this.editableBudgets.find(b => b.id === parentId)
        if (!current) break
      }
      return false
    },
    disabledDate (time) {
      // Disable future dates - only allow today and past dates
      return time.getTime() > Date.now()
    },
    getTodayDate () {
      // Get today's date in YYYY-MM-DD format
      const today = new Date()
      const year = today.getFullYear()
      const month = String(today.getMonth() + 1).padStart(2, '0')
      const day = String(today.getDate()).padStart(2, '0')
      return `${year}-${month}-${day}`
    }
  }
}
</script>

<style scoped>
.ratio-input-wrapper {
  display: flex;
  align-items: center;
  gap: 2px;
}

/* SB Admin 2 Table Styling */
.table th {
  background-color: #f8f9fc;
  border-top: 1px solid #e3e6f0;
  border-bottom: 1px solid #e3e6f0;
  color: #5a5c69;
  font-weight: 600;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.table td {
  border-top: 1px solid #e3e6f0;
  color: #858796;
  vertical-align: middle;
}

.sum-row {
  background-color: #f8f9fc;
  font-weight: bold;
}

.sum-label {
  text-align: right;
  color: #5a5c69;
}

.sum-amount {
  color: #4e73df;
  font-weight: bold;
}

.income-input {
  margin-left: 0;
  padding: 0.375rem 0.75rem;
  border: 1px solid #d1d3e2;
  border-radius: 0.35rem;
  font-size: 0.875rem;
  width: 120px;
  background-color: #fff;
}

.income-input:focus {
  border-color: #bac8f3;
  box-shadow: 0 0 0 0.2rem rgba(78, 115, 223, 0.25);
}
.budget-list {
  width: 100%;
  margin-bottom: 0;
}

.pie-chart-container {
  width: 100%;
  margin-top: 1rem;
}

.pie-chart-container .card-body {
  padding: 1rem;
}
/* Budget item styling - using table styling instead */
.budget-info {
  display: flex;
  align-items: center;
  gap: 8px;
}
.budget-name {
  font-weight: 500;
}
.budget-ratio {
  color: #666;
  font-size: 0.9em;
}
.budget-amount {
  font-weight: bold;
  color: #28a745;
}
.rest-item {
  background: #fff;
  border-radius: 4px;
}
.rest-item .budget-amount {
  color: #dc3545;
}
.budget-name-input {
  width: 120px;
  padding: 0.375rem 0.75rem;
  border: 1px solid #d1d3e2;
  border-radius: 0.35rem;
  font-size: 0.875rem;
  background-color: #fff;
}

.budget-name-input:focus {
  border-color: #bac8f3;
  box-shadow: 0 0 0 0.2rem rgba(78, 115, 223, 0.25);
}

.budget-ratio-input {
  width: 70px;
  padding: 0.375rem 0.75rem;
  border: 1px solid #d1d3e2;
  border-radius: 0.35rem;
  font-size: 0.875rem;
  text-align: right;
  background-color: #fff;
}

.budget-ratio-input:focus {
  border-color: #bac8f3;
  box-shadow: 0 0 0 0.2rem rgba(78, 115, 223, 0.25);
}
/* Removed old button styles - now using Bootstrap classes */
.plan-success {
  color: #1cc88a;
  background-color: #d1ecf1;
  border: 1px solid #bee5eb;
  padding: 0.375rem 0.75rem;
  border-radius: 0.35rem;
  margin-left: 1rem;
  font-size: 0.875rem;
  font-weight: 500;
}

.plan-error {
  color: #e74a3b;
  background-color: #f8d7da;
  border: 1px solid #f5c6cb;
  padding: 0.375rem 0.75rem;
  border-radius: 0.35rem;
  margin-left: 1rem;
  font-size: 0.875rem;
  font-weight: 500;
}
.error-text {
  color: #dc3545 !important;
  font-weight: bold;
}
.input-error {
  border-color: #dc3545 !important;
  color: #dc3545;
}
/* Removed old button styles - now using Bootstrap classes */
.tags-section {
  display: flex;
  align-items: center;
  gap: 8px;
}
.tags-display {
  display: flex;
  align-items: center;
  gap: 4px;
}
.tag {
  background-color: #f8f9fc;
  padding: 0.25rem 0.5rem;
  border-radius: 0.35rem;
  cursor: pointer;
  color: #5a5c69;
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 500;
  border: 1px solid #e3e6f0;
  transition: all 0.15s ease-in-out;
}

.tag:hover {
  background-color: #eaecf4;
  border-color: #d1d3e2;
}
/* Tag color palette */
.tag-color-0 { background: #ffd166; color: #222; }
.tag-color-1 { background: #06d6a0; color: #fff; }
.tag-color-2 { background: #118ab2; color: #fff; }
.tag-color-3 { background: #ef476f; color: #fff; }
.tag-color-4 { background: #8338ec; color: #fff; }
.tag-color-5 { background: #ffbe0b; color: #222; }
.tag-color-6 { background: #3a86ff; color: #fff; }
.tag-color-7 { background: #43aa8b; color: #fff; }
.tag-color-default { background: #f0f0f0; color: #222; }
.editable-text {
  cursor: pointer;
  color: #4e73df;
  border-bottom: 1px dashed #4e73df;
  padding: 0.125rem 0.25rem;
  border-radius: 0.25rem;
  transition: all 0.15s ease-in-out;
}

.editable-text:hover {
  background-color: #f8f9fc;
  color: #2e59d9;
  border-bottom-color: #2e59d9;
}
.add-tag-placeholder {
  color: #aaa;
  cursor: pointer;
  margin-left: 8px;
  font-style: italic;
}
.rest-label {
  color: #888;
  font-style: italic;
}
.rest-ratio-text {
  color: #888;
  font-style: italic;
  font-size: 1em;
  padding-left: 2px;
}
.parent-icon {
  color: #007bff;
  margin-right: 4px;
}
.child-icon {
  color: #28a745;
  margin-right: 4px;
}
.parent-ratio-display {
  color: #888;
  font-style: italic;
}
.read-only-indicator {
  color: #888;
  font-size: 0.8em;
  margin-left: 4px;
}
.budget-name-cell {
  display: flex;
  align-items: center;
}
.parent-budget {
  background-color: #f8f9ff;
  border-left: 3px solid #007bff;
}
.child-budget {
  background-color: #f8fff8;
  border-left: 3px solid #28a745;
}
.parent-budget .budget-name {
  font-weight: 600;
}
.child-budget .budget-name {
  font-weight: 500;
}
.parent-select {
  width: 120px;
}

.parent-select select {
  width: 100%;
  padding: 0.375rem 0.75rem;
  border: 1px solid #d1d3e2;
  border-radius: 0.35rem;
  font-size: 0.875rem;
  background-color: #fff;
  color: #5a5c69;
}

.parent-select select:focus {
  border-color: #bac8f3;
  box-shadow: 0 0 0 0.2rem rgba(78, 115, 223, 0.25);
}

.parent-select select:disabled {
  background-color: #f8f9fc;
  color: #858796;
  cursor: not-allowed;
  border-color: #e3e6f0;
}

.custom-date-picker {
  width: 100% !important;
}

/* Override Element Plus date editor width with higher specificity */
.custom-date-picker.el-date-editor.el-input {
  width: 100% !important;
}

/* Alternative approach - target the wrapper and override CSS variable */
.date-picker-wrapper .custom-date-picker {
  --el-date-editor-width: 100% !important;
  width: 100% !important;
}

/* Even more specific override */
.date-picker-wrapper .el-date-editor.el-input.custom-date-picker {
  width: 100% !important;
  max-width: 100% !important;
}

.custom-date-picker .el-input__wrapper {
  padding: 0.375rem 0.75rem;
  border: 1px solid #d1d3e2;
  border-radius: 0.35rem;
  background-color: #fff;
  box-shadow: none;
  transition: all 0.15s ease-in-out;
}

.custom-date-picker .el-input__wrapper:hover {
  border-color: #bac8f3;
}

.custom-date-picker .el-input__wrapper.is-focus {
  border-color: #bac8f3;
  box-shadow: 0 0 0 0.2rem rgba(78, 115, 223, 0.25);
}

.custom-date-picker .el-input__inner {
  color: #5a5c69;
  font-size: 0.875rem;
  height: auto;
  line-height: 1.5;
}

.custom-date-picker .el-input__prefix {
  color: #858796;
}

.custom-date-picker .el-input__suffix {
  color: #858796;
}

/* Date picker dropdown styling */
.el-picker-panel {
  border: 1px solid #d1d3e2;
  border-radius: 0.35rem;
  box-shadow: 0 0.15rem 1.75rem 0 rgba(58, 59, 69, 0.15);
}

.el-picker-panel__header {
  background-color: #f8f9fc;
  border-bottom: 1px solid #e3e6f0;
  color: #5a5c69;
}

.el-picker-panel__content {
  background-color: #fff;
}

.el-date-table td.today .el-date-table-cell__text {
  color: #4e73df;
  font-weight: 600;
}

.el-date-table td.current:not(.disabled) .el-date-table-cell__text {
  background-color: #4e73df;
  color: #fff;
}

.el-date-table td:hover:not(.disabled) .el-date-table-cell__text {
  background-color: #f8f9fc;
  color: #4e73df;
}
</style>
