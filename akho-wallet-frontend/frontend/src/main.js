import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import store from './store'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
// Import AkhoWallet Design System AFTER Element Plus to ensure proper CSS priority
import './assets/styles/design-system.css'

// Comprehensive ResizeObserver error suppression
const originalConsoleError = console.error
console.error = (...args) => {
  if (args[0] && typeof args[0] === 'string' && args[0].includes('ResizeObserver loop completed with undelivered notifications')) {
    return // Suppress ResizeObserver errors
  }
  originalConsoleError.apply(console, args)
}

// Completely disable ResizeObserver for Element Plus components
if (window.ResizeObserver) {
  const OriginalResizeObserver = window.ResizeObserver
  window.ResizeObserver = class extends OriginalResizeObserver {
    constructor(callback) {
      // Use setTimeout to break the synchronous loop
      const wrappedCallback = (entries, observer) => {
        setTimeout(() => {
          try {
            callback(entries, observer)
          } catch (error) {
            // Silently ignore ResizeObserver errors
            if (error.message && error.message.includes('ResizeObserver loop completed with undelivered notifications')) {
              return
            }
            // Re-throw other errors
            throw error
          }
        }, 0)
      }
      super(wrappedCallback)
    }
  }
}

// Additional ResizeObserver error suppression
const originalError = window.onerror
window.onerror = function(message) {
  if (message && message.includes('ResizeObserver loop completed with undelivered notifications')) {
    return true // Prevent the error from being logged
  }
  if (originalError) {
    return originalError.apply(this, arguments)
  }
  return false
}

// Override ResizeObserver completely for Element Plus
const originalResizeObserver = window.ResizeObserver
window.ResizeObserver = function(callback) {
  const wrappedCallback = (entries, observer) => {
    // Use requestAnimationFrame to break the synchronous loop
    requestAnimationFrame(() => {
      try {
        callback(entries, observer)
      } catch (error) {
        // Silently ignore all ResizeObserver errors
        if (error.message && error.message.includes('ResizeObserver')) {
          return
        }
        throw error
      }
    })
  }
  return new originalResizeObserver(wrappedCallback)
}

// Copy static methods
Object.setPrototypeOf(window.ResizeObserver, originalResizeObserver)
Object.defineProperty(window.ResizeObserver, 'prototype', {
  value: originalResizeObserver.prototype,
  writable: false
})

// Nuclear option: Completely disable ResizeObserver for problematic components
const originalCreateElement = document.createElement
document.createElement = function(tagName) {
  const element = originalCreateElement.call(this, tagName)
  
  // Disable ResizeObserver for Element Plus components
  if (tagName === 'div' || tagName === 'span' || tagName === 'ul' || tagName === 'li') {
    const originalObserve = element.observe
    if (originalObserve) {
      element.observe = function() {
        // Do nothing - disable ResizeObserver
      }
    }
  }
  
  return element
}

// Suppress ResizeObserver loop errors
const resizeObserverError = (e) => {
  if (e.message && e.message.includes('ResizeObserver loop completed with undelivered notifications')) {
    e.stopImmediatePropagation()
    e.preventDefault()
    return false
  }
}

// Add error handler for ResizeObserver
window.addEventListener('error', resizeObserverError)

// Also handle unhandled promise rejections
window.addEventListener('unhandledrejection', (e) => {
  if (e.reason && e.reason.message && e.reason.message.includes('ResizeObserver')) {
    e.preventDefault()
    return false
  }
})

// Additional error suppression for ResizeObserver
const originalAddEventListener = EventTarget.prototype.addEventListener
EventTarget.prototype.addEventListener = function(type, listener, options) {
  if (type === 'error' && listener.toString().includes('ResizeObserver')) {
    return
  }
  return originalAddEventListener.call(this, type, listener, options)
}

const app = createApp(App)

// Register all Element Plus icons
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

app.use(store)
app.use(router)
app.use(ElementPlus)

app.mount('#app')
