<template>
  <el-dialog
    v-model="visible"
    :width="width"
    :close-on-click-modal="false"
    :close-on-press-escape="false"
    @close="handleClose"
    class="akho-modal"
    :show-close="false"
  >
    <template #header="{ close, titleId, titleClass }">
      <div class="akho-modal-header">
        <div class="akho-modal-header-content">
          <i :class="headerIcon" class="akho-modal-header-icon"></i>
          <h4 :id="titleId" :class="titleClass">
            {{ title }}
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

    <div class="akho-modal-content">
      <slot name="content">
        <el-form 
          :model="formData" 
          :rules="rules" 
          ref="formRef" 
          :label-width="labelWidth"
          label-position="left"
          size="default"
          class="akho-form"
        >
          <slot name="form"></slot>
        </el-form>
      </slot>
    </div>
    
    <template #footer>
      <div class="akho-dialog-footer">
        <el-button @click="handleCancel" size="default">
          <i class="fas fa-times"></i>
          {{ cancelText }}
        </el-button>
        <el-button 
          type="primary" 
          @click="handleSubmit" 
          :loading="isLoading"
          size="default"
          class="akho-save-button"
        >
          <i class="fas fa-save" v-if="!isLoading"></i>
          {{ submitText }}
        </el-button>
      </div>
    </template>
  </el-dialog>
</template>

<script>
import { ref, computed, watch } from 'vue'

export default {
  name: 'AkhoModal',
  props: {
    modelValue: {
      type: Boolean,
      default: false
    },
    title: {
      type: String,
      default: 'Modal Title'
    },
    headerIcon: {
      type: String,
      default: 'fas fa-wallet'
    },
    width: {
      type: String,
      default: '700px'
    },
    formData: {
      type: Object,
      default: () => ({})
    },
    rules: {
      type: Object,
      default: () => ({})
    },
    labelWidth: {
      type: String,
      default: '140px'
    },
    submitText: {
      type: String,
      default: 'Submit'
    },
    cancelText: {
      type: String,
      default: 'Cancel'
    },
    isLoading: {
      type: Boolean,
      default: false
    }
  },
  emits: ['update:modelValue', 'submit', 'cancel', 'close'],
  setup(props, { emit }) {
    const formRef = ref(null)
    const visible = computed({
      get: () => props.modelValue,
      set: (value) => emit('update:modelValue', value)
    })

    const handleClose = () => {
      visible.value = false
      emit('close')
    }

    const handleCancel = () => {
      visible.value = false
      emit('cancel')
    }

    const handleSubmit = async () => {
      if (formRef.value) {
        try {
          await formRef.value.validate()
          emit('submit', props.formData)
        } catch (error) {
          console.error('Form validation failed:', error)
        }
      } else {
        emit('submit', props.formData)
      }
    }

    return {
      formRef,
      visible,
      handleClose,
      handleCancel,
      handleSubmit
    }
  }
}
</script>
