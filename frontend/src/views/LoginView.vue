<template>
  <div class="flex items-center justify-center min-h-[80vh]">
    <el-card class="w-full max-w-md shadow-xl border-0 rounded-xl overflow-hidden">
      <div class="text-center mb-8">
        <h2 class="text-3xl font-extrabold text-gray-900">Welcome Back</h2>
        <p class="mt-2 text-sm text-gray-600">Login to access your AI travel planner</p>
      </div>

      <el-form :model="loginForm" :rules="rules" ref="formRef" size="large">
        <el-form-item prop="username">
          <el-input v-model="loginForm.username" placeholder="Username" :prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            placeholder="Password"
            show-password
            :prefix-icon="Lock"
            @keyup.enter="handleLogin"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" class="w-full !rounded-lg" :loading="loading" @click="handleLogin">
            Sign In
          </el-button>
        </el-form-item>
      </el-form>

      <div class="mt-6 text-center text-sm">
        <span class="text-gray-600">Don't have an account? </span>
        <router-link to="/register" class="font-medium text-blue-600 hover:text-blue-500">Sign up</router-link>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { login } from '../api/auth'
import { useAuthStore } from '../stores/authStore'

const router = useRouter()
const authStore = useAuthStore()
const formRef = ref(null)
const loading = ref(false)

const loginForm = reactive({
  username: '',
  password: ''
})

const rules = {
  username: [{ required: true, message: 'Please input username', trigger: 'blur' }],
  password: [{ required: true, message: 'Please input password', trigger: 'blur' }]
}

const handleLogin = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      loading.value = true
      try {
        const response = await login(loginForm.username, loginForm.password)
        authStore.setToken(response.data.access)
        authStore.user = { username: loginForm.username }
        ElMessage.success('Login successful!')
        router.push('/')
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || 'Login failed. Please check your credentials.')
      } finally {
        loading.value = false
      }
    }
  })
}
</script>
