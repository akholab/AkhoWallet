import { ref, reactive } from 'vue'

/**
 * AkhoWallet Modal Composable
 * Provides consistent modal management across the application
 */
export function useModal() {
  const isVisible = ref(false)
  const isLoading = ref(false)
  const formData = reactive({})
  const formRef = ref(null)

  /**
   * Open the modal
   */
  const openModal = () => {
    isVisible.value = true
  }

  /**
   * Close the modal
   */
  const closeModal = () => {
    isVisible.value = false
    resetForm()
  }

  /**
   * Reset form data
   */
  const resetForm = () => {
    Object.keys(formData).forEach(key => {
      if (Array.isArray(formData[key])) {
        formData[key] = []
      } else if (typeof formData[key] === 'boolean') {
        formData[key] = false
      } else if (typeof formData[key] === 'number') {
        formData[key] = 0
      } else {
        formData[key] = ''
      }
    })
    
    if (formRef.value) {
      formRef.value.resetFields()
    }
  }

  /**
   * Set form data
   * @param {Object} data - Form data to set
   */
  const setFormData = (data) => {
    Object.assign(formData, data)
  }

  /**
   * Validate form
   * @returns {Promise<boolean>} - Validation result
   */
  const validateForm = async () => {
    if (!formRef.value) return false
    
    try {
      await formRef.value.validate()
      return true
    } catch (error) {
      console.error('Form validation failed:', error)
      return false
    }
  }

  /**
   * Submit form with loading state
   * @param {Function} submitFunction - Function to execute on submit
   * @returns {Promise<any>} - Submit result
   */
  const submitForm = async (submitFunction) => {
    if (!await validateForm()) return false
    
    isLoading.value = true
    try {
      const result = await submitFunction(formData)
      return result
    } catch (error) {
      console.error('Form submission failed:', error)
      throw error
    } finally {
      isLoading.value = false
    }
  }

  return {
    // State
    isVisible,
    isLoading,
    formData,
    formRef,
    
    // Methods
    openModal,
    closeModal,
    resetForm,
    setFormData,
    validateForm,
    submitForm
  }
}

/**
 * AkhoWallet Form Section Composable
 * Provides consistent form section management
 */
export function useFormSection() {
  const sections = ref([])
  const activeSection = ref(0)

  /**
   * Add a new section
   * @param {Object} section - Section configuration
   */
  const addSection = (section) => {
    sections.value.push({
      id: section.id,
      title: section.title,
      icon: section.icon,
      fields: section.fields || [],
      ...section
    })
  }

  /**
   * Set active section
   * @param {number} index - Section index
   */
  const setActiveSection = (index) => {
    activeSection.value = index
  }

  /**
   * Get section by id
   * @param {string} id - Section id
   * @returns {Object} - Section object
   */
  const getSection = (id) => {
    return sections.value.find(section => section.id === id)
  }

  return {
    sections,
    activeSection,
    addSection,
    setActiveSection,
    getSection
  }
}

/**
 * AkhoWallet Button Composable
 * Provides consistent button management
 */
export function useButton() {
  const buttonStates = reactive({})

  /**
   * Set button loading state
   * @param {string} buttonId - Button identifier
   * @param {boolean} loading - Loading state
   */
  const setButtonLoading = (buttonId, loading) => {
    buttonStates[buttonId] = { loading }
  }

  /**
   * Set button disabled state
   * @param {string} buttonId - Button identifier
   * @param {boolean} disabled - Disabled state
   */
  const setButtonDisabled = (buttonId, disabled) => {
    buttonStates[buttonId] = { ...buttonStates[buttonId], disabled }
  }

  /**
   * Get button state
   * @param {string} buttonId - Button identifier
   * @returns {Object} - Button state
   */
  const getButtonState = (buttonId) => {
    return buttonStates[buttonId] || { loading: false, disabled: false }
  }

  return {
    buttonStates,
    setButtonLoading,
    setButtonDisabled,
    getButtonState
  }
}
