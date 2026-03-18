<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center bg-white p-6 rounded-xl shadow-sm">
      <h2 class="text-2xl font-bold text-gray-800">My Travel Plans</h2>
      <el-button type="primary" plain @click="fetchPlans" :icon="Refresh">Refresh</el-button>
    </div>

    <div v-if="loading" class="flex justify-center p-12">
      <el-spinner size="large" />
    </div>
    
    <div v-else-if="plans.length === 0" class="bg-white p-12 rounded-xl text-center shadow-sm">
      <el-empty description="No travel plans yet. Go to the Home tab to generate one!" />
    </div>

    <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <el-card v-for="plan in plans" :key="plan.id" class="shadow-sm hover:shadow-md transition-shadow duration-300 border-0 rounded-xl" :body-style="{ padding: '0px' }">
        <div class="p-6">
          <div class="flex justify-between items-start mb-4">
            <h3 class="font-bold text-lg text-gray-800 line-clamp-1 flex-1 mr-4">Plan #{{ plan.id }}</h3>
            <el-tag :type="getStatusType(plan.status)" effect="light" round size="small">
              {{ plan.status.toUpperCase() }}
            </el-tag>
          </div>
          
          <div class="text-gray-500 text-sm mb-4 bg-gray-50 p-3 rounded-lg flex items-start">
            <el-icon class="mr-2 mt-0.5"><ChatLineSquare /></el-icon>
            <span class="line-clamp-2 italic">"{{ plan.prompt }}"</span>
          </div>
          
          <div class="flex justify-between items-center text-xs text-gray-400 border-t pt-4">
            <span>{{ new Date(plan.created_at).toLocaleDateString() }}</span>
            <div class="space-x-2">
              <el-button type="primary" size="small" link :disabled="plan.status !== 'success'" @click="viewDetails(plan)">
                Details
              </el-button>
              <el-popconfirm title="Are you sure?" @confirm="handleDelete(plan.id)">
                <template #reference>
                  <el-button type="danger" size="small" link>Delete</el-button>
                </template>
              </el-popconfirm>
            </div>
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Refresh, ChatLineSquare } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { getPlans, deletePlan } from '../api/plans'

const plans = ref([])
const loading = ref(true)

const fetchPlans = async () => {
  loading.value = true
  try {
    const response = await getPlans()
    plans.value = response.data
  } catch (error) {
    ElMessage.error('Failed to fetch travel plans.')
  } finally {
    loading.value = false
  }
}

const handleDelete = async (id) => {
  try {
    await deletePlan(id)
    ElMessage.success('Plan deleted')
    fetchPlans()
  } catch (error) {
    ElMessage.error('Failed to delete plan')
  }
}

const viewDetails = (plan) => {
  ElMessage.info('Detail view not fully implemented in this mockup.')
}

const getStatusType = (status) => {
  switch(status) {
    case 'success': return 'success'
    case 'pending': return 'warning'
    case 'unsat_failed': return 'danger'
    default: return 'info'
  }
}

onMounted(() => {
  fetchPlans()
})
</script>
