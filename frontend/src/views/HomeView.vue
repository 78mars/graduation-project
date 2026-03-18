<template>
  <div class="home-wrapper">
    <!-- ======== VIDEO BACKGROUND ======== -->
    <div class="video-container">
      <video
        ref="videoRef"
        class="bg-video"
        autoplay
        muted
        loop
        playsinline
        @error="onVideoError"
      >
        <source src="/bg-video.mp4" type="video/mp4" />
      </video>
      <!-- Dark gradient overlay -->
      <div class="video-overlay"></div>
    </div>

    <!-- ======== TOP BAR ======== -->
    <header class="top-bar">
      <!-- Logo -->
      <div class="logo">
        <span class="logo-icon">✦</span>
        <span class="logo-text">Wanderlust AI</span>
      </div>

      <!-- Center Search Bar -->
      <div class="search-bar-wrapper">
        <div class="search-bar">
          <span class="search-icon">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          </span>
          <input
            v-model="searchQuery"
            class="search-input"
            placeholder="Explore destinations, cities, experiences..."
            @keyup.enter="handleSearch"
          />
          <button class="search-btn" @click="handleSearch">Search</button>
        </div>
      </div>

      <!-- Right Avatar -->
      <div class="user-area" @click.stop="toggleDropdown" ref="avatarRef">
        <div class="notification-badge" v-if="hasNotification"></div>
        <div class="avatar">
          <span>{{ userInitial }}</span>
        </div>
        <span class="username-label">{{ displayName }}</span>
        <svg class="chevron" :class="{ rotated: showDropdown }" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"/></svg>

        <!-- Dropdown -->
        <transition name="dropdown-fade">
          <div class="dropdown-menu glass" v-if="showDropdown">
            <div class="dropdown-header">
              <div class="avatar-lg">{{ userInitial }}</div>
              <div>
                <div class="dropdown-name">{{ displayName }}</div>
                <div class="dropdown-email">traveler@example.com</div>
              </div>
            </div>
            <div class="dropdown-divider"></div>
            <ul class="dropdown-list">
              <li class="dropdown-item" @click="handleNav('profile')">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
                My Profile
              </li>
              <li class="dropdown-item" @click="handleNav('history')">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="12 8 12 12 14 14"/><path d="M3.05 11a9 9 0 1 0 .5-4.5"/><polyline points="3 3 3 7 7 7"/></svg>
                My Plans
              </li>
              <li class="dropdown-item" @click="handleNav('settings')">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
                Settings
              </li>
              <div class="dropdown-divider"></div>
              <li class="dropdown-item danger" @click="handleLogout">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
                Logout
              </li>
            </ul>
          </div>
        </transition>
      </div>
    </header>

    <!-- ======== LEFT SIDEBAR ======== -->
    <aside class="sidebar glass" :class="{ collapsed: isSidebarCollapsed }">
      <!-- Sidebar Toggle Button -->
      <button class="sidebar-toggle" @click="isSidebarCollapsed = !isSidebarCollapsed" :title="isSidebarCollapsed ? 'Expand' : 'Collapse'">
        <svg v-if="!isSidebarCollapsed" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="15 18 9 12 15 6"/></svg>
        <svg v-else width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"/></svg>
      </button>

      <div class="sidebar-content">
        <div class="sidebar-header">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="12 8 12 12 14 14"/><path d="M3.05 11a9 9 0 1 0 .5-4.5"/></svg>
          <span>Recent Plans</span>
        </div>

        <!-- Plan List -->
        <div class="plan-list" v-if="!isLoadingPlans">
          <div
            v-for="plan in plans"
            :key="plan.id"
            class="plan-item"
            @click="selectPlan(plan)"
          >
            <div class="plan-icon">🗺️</div>
            <div class="plan-info">
              <div class="plan-title">{{ truncate(plan.prompt, 30) }}</div>
              <div class="plan-meta">
                <span :class="['plan-status', plan.status]">{{ plan.status }}</span>
                <span class="plan-date">{{ formatDate(plan.created_at) }}</span>
              </div>
            </div>
          </div>
          <div v-if="plans.length === 0" class="plans-empty">
            <div class="empty-icon">🌏</div>
            <p>No plans yet.<br/>Start your first journey!</p>
          </div>
        </div>
        <div class="plan-list-loading" v-else>
          <div class="skeleton" v-for="i in 3" :key="i"></div>
        </div>

        <!-- New Plan Button -->
        <button class="new-plan-btn" @click="startPlanning">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          New Plan
        </button>
      </div>
    </aside>

    <!-- ======== CENTER HERO CTA ======== -->
    <main class="hero-center" :class="{ shifted: !isSidebarCollapsed }">
      <div class="hero-content">
        <p class="hero-tagline">AI-Powered · Formally Verified</p>
        <h1 class="hero-title">Where Will You<br/><span class="gradient-text">Go Next?</span></h1>
        <p class="hero-subtitle">
          Craft rigorously verified, budget-perfect travel itineraries with the power of advanced AI and formal verification tools.
        </p>
        <div class="cta-group">
          <button class="cta-primary" @click="startPlanning">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="5 3 19 12 5 21 5 3"/></svg>
            Start Planning
          </button>
          <button class="cta-secondary" @click="handleNav('history')">
            View My Plans
          </button>
        </div>
      </div>

      <!-- Floating Stat Cards -->
      <div class="stats-row">
        <div class="stat-card glass">
          <div class="stat-number">10K+</div>
          <div class="stat-label">Trips Planned</div>
        </div>
        <div class="stat-card glass">
          <div class="stat-number">98%</div>
          <div class="stat-label">Constraint Met</div>
        </div>
        <div class="stat-card glass">
          <div class="stat-number">50+</div>
          <div class="stat-label">Destinations</div>
        </div>
      </div>
    </main>

    <!-- ======== Plan Modal ======== -->
    <transition name="modal-fade">
      <div class="modal-backdrop" v-if="showPlanModal" @click.self="showPlanModal = false">
        <div class="modal-container glass-dark">
          <div class="modal-header">
            <h2>New Travel Plan</h2>
            <button class="modal-close" @click="showPlanModal = false">✕</button>
          </div>
          <div class="modal-body">
            <label class="modal-label">Describe your ideal trip</label>
            <textarea
              v-model="newPlanPrompt"
              class="modal-textarea"
              rows="5"
              placeholder="e.g., 7 days in Tokyo with a $3000 budget, prefer cultural experiences and local cuisine, 4-star hotel..."
            ></textarea>
          </div>
          <div class="modal-footer">
            <button class="cta-secondary small" @click="showPlanModal = false">Cancel</button>
            <button class="cta-primary small" :class="{ loading: isSubmitting }" @click="submitPlan" :disabled="isSubmitting">
              <span v-if="!isSubmitting">Generate Plan</span>
              <span v-else class="spinner"></span>
            </button>
          </div>
        </div>
      </div>
    </transition>

  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'
import { getPlans, generatePlan } from '../api/plans'

const router = useRouter()
const authStore = useAuthStore()

// ── State ──────────────────────────────────────────────
const searchQuery = ref('')
const showDropdown = ref(false)
const isSidebarCollapsed = ref(false)
const plans = ref([])
const isLoadingPlans = ref(false)
const showPlanModal = ref(false)
const newPlanPrompt = ref('')
const isSubmitting = ref(false)
const hasNotification = ref(false)
const avatarRef = ref(null)

// ── Computed ───────────────────────────────────────────
const displayName = computed(() => {
  if (authStore.user?.username) return authStore.user.username
  return 'Traveler'
})
const userInitial = computed(() => displayName.value.charAt(0).toUpperCase())

// ── Video Error Handling ───────────────────────────────
const videoRef = ref(null)
const onVideoError = () => {
  // Video not found – overlay gradient shows through as fallback
}

// ── Dropdown ──────────────────────────────────────────
const toggleDropdown = () => { showDropdown.value = !showDropdown.value }
const closeDropdown = (e) => {
  if (avatarRef.value && !avatarRef.value.contains(e.target)) {
    showDropdown.value = false
  }
}
onMounted(() => document.addEventListener('click', closeDropdown))
onUnmounted(() => document.removeEventListener('click', closeDropdown))

// ── Navigation ─────────────────────────────────────────
const handleNav = (name) => {
  showDropdown.value = false
  if (name === 'history') router.push('/history')
  else if (name === 'login') router.push('/login')
}
const handleLogout = () => {
  authStore.clearAuth()
  showDropdown.value = false
  router.push('/login')
}
const handleSearch = () => {
  if (searchQuery.value.trim()) {
    startPlanning()
  }
}

// ── Plans ──────────────────────────────────────────────
const fetchPlans = async () => {
  if (!authStore.token) return
  isLoadingPlans.value = true
  try {
    const res = await getPlans()
    plans.value = res.data || []
  } catch {
    plans.value = []
  } finally {
    isLoadingPlans.value = false
  }
}

const selectPlan = (plan) => {
  router.push('/history')
}

const startPlanning = () => {
  if (searchQuery.value.trim()) {
    newPlanPrompt.value = searchQuery.value
  }
  showPlanModal.value = true
}

const submitPlan = async () => {
  if (!newPlanPrompt.value.trim()) return
  if (!authStore.token) { router.push('/login'); return }
  isSubmitting.value = true
  try {
    await generatePlan(newPlanPrompt.value)
    showPlanModal.value = false
    newPlanPrompt.value = ''
    await fetchPlans()
  } catch {
    // handle error silently
  } finally {
    isSubmitting.value = false
  }
}

// ── Helpers ────────────────────────────────────────────
const truncate = (str, n) => str && str.length > n ? str.slice(0, n) + '…' : str
const formatDate = (dateStr) => {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
}

onMounted(fetchPlans)
</script>

<style scoped>
/* =========================================
   ROOT & RESET
   ========================================= */
.home-wrapper {
  position: relative;
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  font-family: 'Inter', 'SF Pro Display', -apple-system, sans-serif;
  color: #fff;
}

/* =========================================
   VIDEO BACKGROUND
   ========================================= */
.video-container {
  position: absolute;
  inset: 0;
  z-index: 0;
  background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
}
.bg-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.video-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    to bottom,
    rgba(0, 0, 0, 0.55) 0%,
    rgba(0, 0, 0, 0.3) 40%,
    rgba(0, 0, 0, 0.65) 100%
  );
}

/* =========================================
   GLASSMORPHISM UTILITY
   ========================================= */
.glass {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(20px) saturate(180%);
  -webkit-backdrop-filter: blur(20px) saturate(180%);
  border: 1px solid rgba(255, 255, 255, 0.15);
}
.glass-dark {
  background: rgba(10, 10, 20, 0.75);
  backdrop-filter: blur(30px) saturate(160%);
  -webkit-backdrop-filter: blur(30px) saturate(160%);
  border: 1px solid rgba(255, 255, 255, 0.12);
}

/* =========================================
   TOP BAR
   ========================================= */
.top-bar {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 24px;
  gap: 16px;
  background: linear-gradient(to bottom, rgba(0,0,0,0.5) 0%, transparent 100%);
}

/* Logo */
.logo {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
  text-decoration: none;
}
.logo-icon {
  font-size: 22px;
  color: #a78bfa;
  filter: drop-shadow(0 0 8px rgba(167, 139, 250, 0.8));
}
.logo-text {
  font-size: 18px;
  font-weight: 700;
  letter-spacing: -0.3px;
  background: linear-gradient(135deg, #fff 30%, #a78bfa 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* Search Bar */
.search-bar-wrapper {
  flex: 1;
  max-width: 560px;
  margin: 0 auto;
}
.search-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  background: rgba(255, 255, 255, 0.12);
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  border: 1px solid rgba(255, 255, 255, 0.22);
  border-radius: 50px;
  padding: 10px 8px 10px 18px;
  transition: border-color 0.25s, box-shadow 0.25s;
}
.search-bar:focus-within {
  border-color: rgba(167, 139, 250, 0.7);
  box-shadow: 0 0 0 3px rgba(167, 139, 250, 0.18);
}
.search-icon {
  flex-shrink: 0;
  color: rgba(255,255,255,0.6);
  display: flex;
  align-items: center;
}
.search-input {
  flex: 1;
  background: transparent;
  border: none;
  outline: none;
  color: #fff;
  font-size: 14px;
  min-width: 0;
}
.search-input::placeholder { color: rgba(255,255,255,0.45); }
.search-btn {
  flex-shrink: 0;
  background: linear-gradient(135deg, #7c3aed, #a78bfa);
  border: none;
  border-radius: 40px;
  color: #fff;
  font-size: 13px;
  font-weight: 600;
  padding: 7px 18px;
  cursor: pointer;
  transition: transform 0.15s, box-shadow 0.15s;
}
.search-btn:hover {
  transform: scale(1.04);
  box-shadow: 0 4px 20px rgba(167, 139, 250, 0.5);
}

/* User Area */
.user-area {
  position: relative;
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  flex-shrink: 0;
  padding: 6px 14px 6px 6px;
  border-radius: 40px;
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.18);
  transition: background 0.2s;
}
.user-area:hover { background: rgba(255,255,255,0.16); }
.avatar {
  width: 34px; height: 34px;
  border-radius: 50%;
  background: linear-gradient(135deg, #7c3aed, #4f46e5);
  display: flex; align-items: center; justify-content: center;
  font-size: 14px; font-weight: 700;
  box-shadow: 0 0 0 2px rgba(167,139,250,0.4);
}
.username-label {
  font-size: 13px; font-weight: 500;
  max-width: 90px;
  overflow: hidden; white-space: nowrap; text-overflow: ellipsis;
}
.chevron {
  color: rgba(255,255,255,0.7);
  transition: transform 0.3s;
}
.chevron.rotated { transform: rotate(180deg); }
.notification-badge {
  position: absolute; top: 8px; right: 10px;
  width: 8px; height: 8px;
  border-radius: 50%; background: #f87171;
  border: 2px solid rgba(0,0,0,0.3);
}

/* Dropdown */
.dropdown-menu {
  position: absolute;
  top: calc(100% + 12px);
  right: 0;
  width: 250px;
  border-radius: 16px;
  padding: 16px 0 8px;
  z-index: 200;
  box-shadow: 0 25px 60px rgba(0,0,0,0.4);
}
.dropdown-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 16px 16px;
}
.avatar-lg {
  width: 44px; height: 44px;
  border-radius: 50%;
  background: linear-gradient(135deg, #7c3aed, #4f46e5);
  display: flex; align-items: center; justify-content: center;
  font-size: 18px; font-weight: 700;
}
.dropdown-name {
  font-size: 14px; font-weight: 600;
}
.dropdown-email {
  font-size: 12px; color: rgba(255,255,255,0.5); margin-top: 2px;
}
.dropdown-divider {
  border: none;
  border-top: 1px solid rgba(255,255,255,0.1);
  margin: 4px 0;
}
.dropdown-list { list-style: none; padding: 4px 0; }
.dropdown-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 16px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.15s;
  color: rgba(255,255,255,0.85);
}
.dropdown-item:hover { background: rgba(255,255,255,0.08); }
.dropdown-item.danger { color: #f87171; }
.dropdown-item.danger:hover { background: rgba(248,113,113,0.1); }

/* Dropdown Transition */
.dropdown-fade-enter-active,
.dropdown-fade-leave-active { transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1); }
.dropdown-fade-enter-from,
.dropdown-fade-leave-to { opacity: 0; transform: translateY(-8px) scale(0.97); }

/* =========================================
   LEFT SIDEBAR
   ========================================= */
.sidebar {
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 280px;
  z-index: 90;
  border-radius: 0 24px 24px 0;
  border-left: none;
  display: flex;
  flex-direction: column;
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), width 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  box-shadow: 4px 0 40px rgba(0,0,0,0.25);
}
.sidebar.collapsed {
  transform: translateX(-260px);
}
.sidebar-toggle {
  position: absolute;
  right: -18px;
  top: 50%;
  transform: translateY(-50%);
  width: 36px; height: 36px;
  border-radius: 50%;
  background: rgba(255,255,255,0.15);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.25);
  cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  color: #fff;
  transition: background 0.2s, box-shadow 0.2s;
  z-index: 10;
}
.sidebar-toggle:hover {
  background: rgba(255,255,255,0.25);
  box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}
.sidebar-content {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 80px 16px 24px;
  gap: 16px;
}
.sidebar-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: rgba(255,255,255,0.6);
  padding: 0 4px;
}
.plan-list {
  flex: 1;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 6px;
  scrollbar-width: thin;
  scrollbar-color: rgba(255,255,255,0.15) transparent;
}
.plan-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  border-radius: 12px;
  cursor: pointer;
  transition: background 0.18s;
  border: 1px solid transparent;
}
.plan-item:hover {
  background: rgba(255,255,255,0.1);
  border-color: rgba(255,255,255,0.15);
}
.plan-icon { font-size: 22px; flex-shrink: 0; }
.plan-info { min-width: 0; }
.plan-title { font-size: 13px; font-weight: 500; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.plan-meta { display: flex; gap: 8px; margin-top: 4px; align-items: center; }
.plan-status {
  font-size: 10px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 20px;
  text-transform: capitalize;
}
.plan-status.success { background: rgba(52,211,153,0.2); color: #34d399; }
.plan-status.pending { background: rgba(251,191,36,0.2); color: #fbbf24; }
.plan-status.failed { background: rgba(248,113,113,0.2); color: #f87171; }
.plan-date { font-size: 11px; color: rgba(255,255,255,0.45); }

.plans-empty {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: rgba(255,255,255,0.45);
  font-size: 13px;
  text-align: center;
}
.empty-icon { font-size: 36px; }
.plan-list-loading { display: flex; flex-direction: column; gap: 10px; }
.skeleton {
  height: 56px;
  border-radius: 12px;
  background: linear-gradient(90deg, rgba(255,255,255,0.05) 25%, rgba(255,255,255,0.12) 50%, rgba(255,255,255,0.05) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}
@keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }

.new-plan-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  padding: 12px;
  border-radius: 12px;
  border: 1px dashed rgba(167,139,250,0.5);
  background: rgba(167,139,250,0.08);
  color: #a78bfa;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
}
.new-plan-btn:hover {
  background: rgba(167,139,250,0.18);
  border-color: #a78bfa;
  box-shadow: 0 4px 20px rgba(167,139,250,0.2);
}

/* =========================================
   HERO CENTER
   ========================================= */
.hero-center {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 10;
  transition: padding-left 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  padding: 80px 24px 24px;
  pointer-events: none;
}
.hero-center.shifted { padding-left: 300px; }
.hero-content {
  text-align: center;
  max-width: 680px;
  pointer-events: all;
}
.hero-tagline {
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #a78bfa;
  margin-bottom: 16px;
  text-shadow: 0 0 20px rgba(167,139,250,0.6);
}
.hero-title {
  font-size: clamp(42px, 6vw, 72px);
  font-weight: 800;
  line-height: 1.1;
  letter-spacing: -1.5px;
  margin-bottom: 20px;
  text-shadow: 0 4px 30px rgba(0,0,0,0.5);
}
.gradient-text {
  background: linear-gradient(135deg, #a78bfa 0%, #60a5fa 50%, #34d399 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 0 20px rgba(167,139,250,0.4));
}
.hero-subtitle {
  font-size: 17px;
  line-height: 1.7;
  color: rgba(255,255,255,0.65);
  margin-bottom: 36px;
  max-width: 520px;
  margin-inline: auto;
}
.cta-group {
  display: flex;
  gap: 14px;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
}
.cta-primary {
  display: flex; align-items: center; gap: 10px;
  padding: 14px 32px;
  border-radius: 50px;
  border: none;
  background: linear-gradient(135deg, #7c3aed 0%, #4f46e5 100%);
  color: #fff;
  font-size: 16px; font-weight: 700;
  cursor: pointer;
  box-shadow: 0 8px 32px rgba(124,58,237,0.5);
  transition: all 0.25s;
  position: relative; overflow: hidden;
}
.cta-primary::before {
  content: '';
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(255,255,255,0.15), transparent);
  opacity: 0; transition: opacity 0.2s;
}
.cta-primary:hover { transform: translateY(-2px); box-shadow: 0 14px 40px rgba(124,58,237,0.65); }
.cta-primary:hover::before { opacity: 1; }
.cta-primary.small { padding: 10px 22px; font-size: 14px; }
.cta-primary.loading { opacity: 0.75; cursor: not-allowed; }

.cta-secondary {
  padding: 13px 28px;
  border-radius: 50px;
  border: 1px solid rgba(255,255,255,0.3);
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(12px);
  color: #fff;
  font-size: 15px; font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
}
.cta-secondary:hover { background: rgba(255,255,255,0.18); border-color: rgba(255,255,255,0.5); }
.cta-secondary.small { padding: 10px 22px; font-size: 14px; }

/* Stats Row */
.stats-row {
  display: flex;
  gap: 16px;
  margin-top: 56px;
  pointer-events: all;
}
.stat-card {
  border-radius: 16px;
  padding: 16px 24px;
  text-align: center;
  min-width: 110px;
  transition: transform 0.25s;
}
.stat-card:hover { transform: translateY(-3px); }
.stat-number { font-size: 24px; font-weight: 800; letter-spacing: -0.5px; }
.stat-label { font-size: 12px; color: rgba(255,255,255,0.55); margin-top: 4px; font-weight: 500; }

/* =========================================
   MODAL
   ========================================= */
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 300;
  background: rgba(0,0,0,0.6);
  backdrop-filter: blur(8px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
.modal-container {
  width: 100%;
  max-width: 540px;
  border-radius: 24px;
  overflow: hidden;
}
.modal-header {
  padding: 24px 28px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}
.modal-header h2 { font-size: 20px; font-weight: 700; }
.modal-close {
  background: rgba(255,255,255,0.1);
  border: none; color: #fff;
  width: 32px; height: 32px;
  border-radius: 50%;
  cursor: pointer; font-size: 14px;
  display: flex; align-items: center; justify-content: center;
  transition: background 0.2s;
}
.modal-close:hover { background: rgba(255,255,255,0.2); }
.modal-body { padding: 24px 28px; }
.modal-label { font-size: 13px; font-weight: 600; color: rgba(255,255,255,0.7); display: block; margin-bottom: 10px; }
.modal-textarea {
  width: 100%;
  background: rgba(255,255,255,0.07);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 12px;
  padding: 14px;
  color: #fff;
  font-size: 14px;
  line-height: 1.6;
  resize: none;
  outline: none;
  font-family: inherit;
  transition: border-color 0.2s;
}
.modal-textarea:focus { border-color: rgba(167,139,250,0.6); }
.modal-textarea::placeholder { color: rgba(255,255,255,0.35); }
.modal-footer {
  padding: 16px 28px 24px;
  display: flex;
  gap: 12px;
  justify-content: flex-end;
}
.spinner {
  display: inline-block;
  width: 16px; height: 16px;
  border: 2px solid rgba(255,255,255,0.4);
  border-top-color: #fff;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

/* Modal Transition */
.modal-fade-enter-active, .modal-fade-leave-active { transition: all 0.3s cubic-bezier(0.16,1,0.3,1); }
.modal-fade-enter-from, .modal-fade-leave-to { opacity: 0; }
.modal-fade-enter-from .modal-container, .modal-fade-leave-to .modal-container { transform: scale(0.95) translateY(10px); }
</style>
