import { createRouter, createWebHistory } from 'vue-router'

// 页面组件
import Login from '../views/Login.vue'
import Layout from '../views/Layout.vue'
import Home from '../views/Home.vue'
import ChartView from '../views/ChartView.vue'
import Upload from '../views/Upload.vue'

const routes = [
  {
    path: '/',
    redirect: '/login'
  },

  {
    path: '/login',
    component: Login
  },

  {
    path: '/',
    component: Layout,
    meta: { requiresAuth: true },
    children: [
      {
        path: 'home',
        component: Home
      },
      {
        path: 'score/:id',
        component: ChartView,
        props: true
      },
      {
        path: 'upload/:id',
        component: Upload,
        props: true
      }
    ]
  },

  // ⭐ 防止乱跳
  {
    path: '/:pathMatch(.*)*',
    redirect: '/login'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})


// ✅ Vue3正确写法（不要用 next🔥）
router.beforeEach((to) => {
  const user = sessionStorage.getItem('username')

  if (to.meta.requiresAuth && !user) {
    return '/login'
  }

  return true
})

export default router