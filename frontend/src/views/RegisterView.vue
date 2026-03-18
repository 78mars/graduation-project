<template>
  <div class="flex items-center justify-center min-h-[80vh]">
    <el-card class="w-full max-w-md shadow-xl border-0 rounded-xl overflow-hidden">
      <div class="text-center mb-8">
        <h2 class="text-3xl font-extrabold text-gray-900">Create Account</h2>
        <p class="mt-2 text-sm text-gray-600">Start your intelligent travel planning journey</p>
      </div>

      <el-form :model="registerForm" :rules="rules" ref="formRef" size="large">
        <el-form-item prop="username">
          <el-input v-model="registerForm.username" placeholder="Username" :prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="email">
          <el-input v-model="registerForm.email" placeholder="Email (Optional)" :prefix-icon="Message" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input
            v-model="registerForm.password"
            type="password"
            placeholder="Password"
            show-password
            :prefix-icon="Lock"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="success" class="w-full !rounded-lg" :loading="loading" @click="handleRegister">
            Sign Up
          </el-button>
        </el-form-item>
      </el-form>

      <div class="mt-6 text-center text-sm">
        <span class="text-gray-600">Already have an account? </span>
        <router-link to="/login" class="font-medium text-blue-600 hover:text-blue-500">Sign in</router-link>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock, Message } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { register } from '../api/auth'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)

const registerForm = reactive({
  username: '',
  email: '',
  password: ''
})

const rules = {
  username: [{ required: true, message: 'Please input username', trigger: 'blur' }],
  password: [
    { required: true, message: 'Please input password', trigger: 'blur' },
    { min: 6, message: 'Password length must be at least 6 characters', trigger: 'blur' }
  ]
}

const handleRegister = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      loading.value = true
      try {
        await register(registerForm.username, registerForm.email, registerForm.password)
        ElMessage.success('Registration successful! Please sign in.')
        router.push('/login')
      } catch (error) {
        if (error.response?.data) {
          const errors = Object.values(error.response.data).flat().join(', ')
          ElMessage.error(errors)
        } else {
          ElMessage.error('Registration failed.')
        }
      } finally {
        loading.value = false
      }
    }
  })
}
</script>
