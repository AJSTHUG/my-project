import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import axios from 'axios'

// ⭐ 关键：让 Django session 生效
axios.defaults.withCredentials = true

const app = createApp(App)

app.use(router)
app.use(ElementPlus)
app.mount('#app')