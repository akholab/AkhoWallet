<template>
  <div class="profile-container">
    <div class="profile-card">
      <h2>Profile Settings</h2>

      <div v-if="successMessage" class="success-message">
        {{ successMessage }}
      </div>

      <div v-if="error" class="error-message">
        {{ error }}
      </div>

      <!-- Profile Information Form -->
      <form @submit.prevent="handleUpdateProfile" class="profile-form">
        <h3>Personal Information</h3>

        <div class="form-row">
          <div class="form-group">
            <label for="first_name">First Name</label>
            <input
              id="first_name"
              v-model="profileForm.first_name"
              type="text"
              placeholder="Enter your first name"
              class="form-control"
            />
          </div>

          <div class="form-group">
            <label for="last_name">Last Name</label>
            <input
              id="last_name"
              v-model="profileForm.last_name"
              type="text"
              placeholder="Enter your last name"
              class="form-control"
            />
          </div>
        </div>

        <div class="form-group">
          <label for="email">Email</label>
          <input
            id="email"
            v-model="profileForm.email"
            type="email"
            required
            placeholder="Enter your email"
            class="form-control"
          />
        </div>

        <div class="form-group">
          <label for="phone_number">Phone Number</label>
          <input
            id="phone_number"
            v-model="profileForm.profile.phone_number"
            type="tel"
            placeholder="Enter your phone number"
            class="form-control"
          />
        </div>

        <div class="form-group">
          <label for="date_of_birth">Date of Birth</label>
          <input
            id="date_of_birth"
            v-model="profileForm.profile.date_of_birth"
            type="date"
            class="form-control"
          />
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="btn btn-primary"
        >
          {{ loading ? 'Updating...' : 'Update Profile' }}
        </button>
      </form>

      <!-- Change Password Form -->
      <form @submit.prevent="handleChangePassword" class="password-form">
        <h3>Change Password</h3>

        <div class="form-group">
          <label for="old_password">Current Password</label>
          <input
            id="old_password"
            v-model="passwordForm.old_password"
            type="password"
            required
            placeholder="Enter current password"
            class="form-control"
          />
        </div>

        <div class="form-group">
          <label for="new_password">New Password</label>
          <input
            id="new_password"
            v-model="passwordForm.new_password"
            type="password"
            required
            placeholder="Enter new password"
            class="form-control"
          />
        </div>

        <div class="form-group">
          <label for="new_password_confirm">Confirm New Password</label>
          <input
            id="new_password_confirm"
            v-model="passwordForm.new_password_confirm"
            type="password"
            required
            placeholder="Confirm new password"
            class="form-control"
          />
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="btn btn-secondary"
        >
          {{ loading ? 'Changing...' : 'Change Password' }}
        </button>
      </form>

      <!-- Logout Section -->
      <div class="logout-section">
        <button @click="handleLogout" class="btn btn-danger">
          Logout
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useStore } from 'vuex'
import { useRouter } from 'vue-router'

export default {
  name: 'ProfileView',
  setup () {
    const store = useStore()
    const router = useRouter()

    const profileForm = ref({
      first_name: '',
      last_name: '',
      email: '',
      profile: {
        phone_number: '',
        date_of_birth: ''
      }
    })

    const passwordForm = ref({
      old_password: '',
      new_password: '',
      new_password_confirm: ''
    })

    const successMessage = ref('')

    const loading = computed(() => store.getters.isLoading)
    const error = computed(() => store.getters.authError)
    const currentUser = computed(() => store.getters.currentUser)

    const loadUserData = () => {
      if (currentUser.value) {
        profileForm.value = {
          first_name: currentUser.value.first_name || '',
          last_name: currentUser.value.last_name || '',
          email: currentUser.value.email || '',
          profile: {
            phone_number: currentUser.value.profile?.phone_number || '',
            date_of_birth: currentUser.value.profile?.date_of_birth || ''
          }
        }
      }
    }

    const handleUpdateProfile = async () => {
      try {
        await store.dispatch('updateProfile', profileForm.value)
        successMessage.value = 'Profile updated successfully!'
        setTimeout(() => {
          successMessage.value = ''
        }, 3000)
      } catch (err) {
        console.error('Profile update failed:', err)
      }
    }

    const handleChangePassword = async () => {
      if (passwordForm.value.new_password !== passwordForm.value.new_password_confirm) {
        store.commit('SET_ERROR', 'New passwords do not match')
        return
      }

      try {
        await store.dispatch('changePassword', {
          old_password: passwordForm.value.old_password,
          new_password: passwordForm.value.new_password,
          new_password_confirm: passwordForm.value.new_password_confirm
        })

        successMessage.value = 'Password changed successfully!'
        passwordForm.value = {
          old_password: '',
          new_password: '',
          new_password_confirm: ''
        }

        setTimeout(() => {
          successMessage.value = ''
        }, 3000)
      } catch (err) {
        console.error('Password change failed:', err)
      }
    }

    const handleLogout = async () => {
      await store.dispatch('logout')
      router.push('/login')
    }

    onMounted(() => {
      loadUserData()
    })

    return {
      profileForm,
      passwordForm,
      loading,
      error,
      successMessage,
      handleUpdateProfile,
      handleChangePassword,
      handleLogout
    }
  }
}
</script>

<style scoped>
.profile-container {
  display: flex;
  justify-content: center;
  align-items: flex-start;
  min-height: 100vh;
  background-color: #f5f5f5;
  padding: 2rem 1rem;
}

.profile-card {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 600px;
}

.profile-card h2 {
  text-align: center;
  margin-bottom: 2rem;
  color: #333;
}

.profile-card h3 {
  margin-bottom: 1rem;
  color: #555;
  border-bottom: 1px solid #eee;
  padding-bottom: 0.5rem;
}

.profile-form,
.password-form {
  margin-bottom: 2rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid #eee;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.form-group label {
  font-weight: 500;
  color: #555;
}

.form-control {
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
}

.form-control:focus {
  outline: none;
  border-color: #007bff;
  box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.25);
}

.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  cursor: pointer;
  transition: background-color 0.2s;
  margin-right: 0.5rem;
}

.btn-primary {
  background-color: #007bff;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background-color: #0056b3;
}

.btn-secondary {
  background-color: #6c757d;
  color: white;
}

.btn-secondary:hover:not(:disabled) {
  background-color: #545b62;
}

.btn-danger {
  background-color: #dc3545;
  color: white;
}

.btn-danger:hover:not(:disabled) {
  background-color: #c82333;
}

.btn:disabled {
  background-color: #6c757d;
  cursor: not-allowed;
}

.success-message {
  color: #155724;
  background-color: #d4edda;
  border: 1px solid #c3e6cb;
  padding: 0.75rem;
  border-radius: 4px;
  margin-bottom: 1rem;
}

.error-message {
  color: #dc3545;
  background-color: #f8d7da;
  border: 1px solid #f5c6cb;
  padding: 0.75rem;
  border-radius: 4px;
  margin-bottom: 1rem;
}

.logout-section {
  text-align: center;
  margin-top: 2rem;
}

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
  }

  .profile-container {
    padding: 1rem 0.5rem;
  }

  .profile-card {
    padding: 1.5rem;
  }
}
</style>
