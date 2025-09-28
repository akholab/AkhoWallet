<template>
  <div class="akho-form-section">
    <div class="akho-section-header">
      <i :class="icon" class="akho-section-icon"></i>
      <h5 class="akho-section-title">{{ title }}</h5>
    </div>
    <slot></slot>
  </div>
</template>

<script>
export default {
  name: 'AkhoFormSection',
  props: {
    title: {
      type: String,
      required: true
    },
    icon: {
      type: String,
      default: 'fas fa-info-circle'
    }
  }
}
</script>
