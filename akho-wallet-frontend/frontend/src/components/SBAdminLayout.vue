<template>
  <div id="page-top">
    <div id="wrapper">
      <!-- Sidebar -->
      <ul class="navbar-nav bg-gradient-primary sidebar sidebar-dark accordion" :class="{ toggled: isSidebarCollapsed }" id="accordionSidebar">
        <router-link class="sidebar-brand d-flex align-items-center justify-content-center" to="/">
          <div class="sidebar-brand-icon rotate-n-15">
            <i class="fas fa-wallet"></i>
          </div>
          <div class="sidebar-brand-text mx-3">AkhoWallet</div>
        </router-link>
        <hr class="sidebar-divider my-0">
        <li class="nav-item">
          <router-link class="nav-link" to="/dashboard">
            <i class="fas fa-fw fa-tachometer-alt"></i>
            <span>Dashboard</span>
          </router-link>
        </li>
        <hr class="sidebar-divider">
        <div class="sidebar-heading">Pages</div>
        <li class="nav-item">
          <router-link class="nav-link" to="/wallet">
            <i class="fas fa-wallet"></i>
            <span>Wallet</span>
          </router-link>
        </li>
        <li class="nav-item">
          <router-link class="nav-link" to="/budgets">
            <i class="fas fa-chart-pie"></i>
            <span>Budgets</span>
          </router-link>
        </li>
        <li class="nav-item">
          <a class="nav-link disabled" href="#" tabindex="-1" aria-disabled="true">
            <i class="fas fa-file-alt"></i>
            <span>Transactions</span>
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link disabled" href="#" tabindex="-1" aria-disabled="true">
            <i class="fas fa-chart-line"></i>
            <span>Portfolio</span>
          </a>
        </li>
        <li class="nav-item">
          <router-link class="nav-link" to="/profile">
            <i class="fas fa-user"></i>
            <span>Profile</span>
          </router-link>
        </li>
        <li class="nav-item">
          <router-link class="nav-link" to="/budget-history">
            <i class="fas fa-history"></i>
            <span>Budget History</span>
          </router-link>
        </li>
        <hr class="sidebar-divider d-none d-md-block">
        <div class="text-center d-none d-md-inline">
          <button class="rounded-circle border-0" id="sidebarToggle" @click="toggleSidebar"></button>
        </div>
      </ul>
      <!-- End Sidebar -->

      <!-- Content Wrapper -->
      <div id="content-wrapper" class="d-flex flex-column">
        <div id="content">
          <!-- Topbar -->
          <nav class="navbar navbar-expand navbar-light bg-white topbar mb-4 static-top shadow">
            <button id="sidebarToggleTop" class="btn btn-link d-md-none rounded-circle mr-3" @click="toggleSidebar">
              <i class="fa fa-bars"></i>
            </button>
            <ul class="navbar-nav ml-auto">
              <li class="nav-item dropdown no-arrow">
                <a class="nav-link dropdown-toggle" href="#" role="button">
                  <span class="mr-2 d-none d-lg-inline text-gray-600 small">{{ currentUserName }}</span>
                  <img class="img-profile rounded-circle" src="/img/undraw_profile.svg" />
                </a>
              </li>
            </ul>
          </nav>
          <!-- End Topbar -->

          <!-- Main Content Area -->
          <div class="container-fluid">
            <router-view />
          </div>
        </div>

        <!-- Footer -->
        <footer class="sticky-footer bg-white">
          <div class="container my-auto">
            <div class="copyright text-center my-auto">
              <span>Copyright &copy; AkhoWallet</span>
            </div>
          </div>
        </footer>
        <!-- End Footer -->
      </div>
      <!-- End Content Wrapper -->
    </div>
  </div>
</template>

<script>
import { computed, ref, onMounted } from 'vue'
import { useStore } from 'vuex'

export default {
  name: 'SBAdminLayout',
  setup () {
    const store = useStore()
    const currentUserName = computed(() => store.getters.currentUser?.username || 'Guest')

    const isSidebarCollapsed = ref(true)

    const syncBodyClass = () => {
      const body = document.body
      if (isSidebarCollapsed.value) {
        body.classList.add('sidebar-toggled')
      } else {
        body.classList.remove('sidebar-toggled')
      }
    }

    const toggleSidebar = () => {
      isSidebarCollapsed.value = !isSidebarCollapsed.value
      syncBodyClass()
    }

    onMounted(() => {
      syncBodyClass()
    })

    return { currentUserName, isSidebarCollapsed, toggleSidebar }
  }
}
</script>

<style scoped>
/***** Keep component-specific overrides minimal; rely on SB Admin 2 CSS *****/
.container-fluid {
  min-height: calc(100vh - 116px);
}

/* Fix sidebar positioning to prevent scrolling */
.sidebar {
  position: fixed !important;
  top: 0;
  left: 0;
  height: 100vh;
  z-index: 1000;
  overflow-y: auto;
  /* Hide scrollbar for Chrome, Safari and Opera */
  scrollbar-width: none; /* Firefox */
  -ms-overflow-style: none; /* IE and Edge */
}

/* Hide scrollbar for Chrome, Safari and Opera */
.sidebar::-webkit-scrollbar {
  display: none;
}

/* Adjust content wrapper margin to account for fixed sidebar */
#content-wrapper {
  margin-left: 6.5rem;
}

/* When sidebar is expanded, adjust margin */
body:not(.sidebar-toggled) #content-wrapper {
  margin-left: 14rem;
}

/* When sidebar is toggled (collapsed), adjust margin */
body.sidebar-toggled #content-wrapper {
  margin-left: 6.5rem;
}

/* Ensure proper spacing on mobile */
@media (max-width: 768px) {
  .sidebar {
    margin-left: -14rem;
  }
  
  .sidebar.toggled {
    margin-left: 0;
  }
  
  #content-wrapper {
    margin-left: 0;
  }
}
</style>
