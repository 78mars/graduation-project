import api from './index'

export const login = (username, password) => {
    return api.post('auth/login/', { username, password })
}

export const register = (username, email, password) => {
    return api.post('auth/register/', { username, email, password })
}
