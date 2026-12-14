import { defineStore } from 'pinia'
import { ref } from 'vue'

let nextId = 0

export const useAlertStore = defineStore('alert', () => {
  const alerts = ref([])

  function push(type, message, timeout = 3500) {
    const id = ++nextId
    alerts.value.push({ id, type, message })
    if (timeout) {
      setTimeout(() => dismiss(id), timeout)
    }
    return id
  }

  function dismiss(id) {
    alerts.value = alerts.value.filter((alert) => alert.id !== id)
  }

  return {
    alerts,
    push,
    dismiss,
    success: (message, timeout) => push('success', message, timeout),
    error: (message, timeout) => push('error', message, timeout),
    info: (message, timeout) => push('info', message, timeout),
  }
})
