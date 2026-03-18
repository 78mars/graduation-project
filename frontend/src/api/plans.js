import api from './index'

export const getPlans = () => {
    return api.get('plans/')
}

export const getPlanDetail = (id) => {
    return api.get(`plans/${id}/`)
}

export const generatePlan = (prompt) => {
    return api.post('plans/', { prompt })
}

export const deletePlan = (id) => {
    return api.delete(`plans/${id}/`)
}
