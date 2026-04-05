<template>
  <el-container class="layout-container">

    <!-- 左侧菜单 -->
    <el-aside width="220px">
      <div class="logo-box">智能作业系统</div>

      <el-menu
        background-color="#001529"
        text-color="#fff"
        router
      >
        <!-- 首页 -->
        <el-menu-item index="/home">
          <span>📊 成绩分析看板</span>
        </el-menu-item>

        <!-- 作业 -->
        <el-menu-item index="/home">
          <span>📚 作业提交管理</span>
        </el-menu-item>

        <!-- 查重（先占位） -->
        <el-menu-item index="/home">
          <span>🧠 智能查重报告</span>
        </el-menu-item>

        <!-- 退出 -->
        <el-menu-item @click="logout">
          <span style="color:#ff7875;">退出登录</span>
        </el-menu-item>

      </el-menu>
    </el-aside>

    <!-- 右侧 -->
    <el-container>

      <el-header class="top-header">
        <div class="user-info">
          欢迎您，{{ user }}
        </div>
      </el-header>

      <el-main>
        <router-view />
      </el-main>

    </el-container>

  </el-container>
</template>

<script>
export default {
  data() {
    return {
      user: ''
    }
  },
  mounted() {
    this.user = sessionStorage.getItem('user')
  },
  methods: {
    logout() {
      sessionStorage.clear()
      this.$router.push('/login')
    }
  }
}
</script>

<style>
.layout-container { height: 100vh; }
.el-aside { background: #001529; color: white; }

.logo-box {
  height: 60px;
  line-height: 60px;
  text-align: center;
  font-weight: bold;
}

.top-header {
  background: white;
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

.user-info {
  margin-right: 20px;
}
</style>