<template>
  <SBAdminLayout v-if="isAuthenticated" />
  <router-view v-else />
</template>

<script>
import { computed, onMounted } from 'vue'
import { useStore } from 'vuex'
import { useRouter } from 'vue-router'
import SBAdminLayout from '@/components/SBAdminLayout.vue'

export default {
  name: 'App',
  components: { SBAdminLayout },
  setup () {
    const store = useStore()
    const router = useRouter()

    const isAuthenticated = computed(() => store.getters.isAuthenticated)

    const handleLogout = async () => {
      await store.dispatch('logout')
      router.push('/login')
    }

    onMounted(async () => {
      if (store.getters.isAuthenticated) {
        try {
          await store.dispatch('getCurrentUser')
        } catch (error) {
          console.error('Failed to get current user:', error)
        }
      }
    })

    return {
      isAuthenticated,
      handleLogout
    }
  }
}
</script>

<style>
/* relying on SB Admin 2 styles */
</style>
