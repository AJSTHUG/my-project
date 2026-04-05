<template>
  <div class="login-wrapper">
    <div class="login-card">
      <h2 class="title">📚 学生/教师登录</h2>

      <div class="input-group">
        <label>用户名</label>
        <input 
          v-model="username" 
          type="text" 
          placeholder="请输入用户名" 
          @keyup.enter="handleLogin" 
        />
      </div>

      <div class="input-group">
        <label>密码</label>
        <input 
          v-model="password" 
          type="password" 
          placeholder="请输入密码" 
          @keyup.enter="handleLogin" 
        />
      </div>

      <button class="login-btn" @click="handleLogin">登录</button>

      <p v-if="errorMsg" class="error-msg">{{ errorMsg }}</p>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'Login',

  data() {
    return {
      username: '',
      password: '',
      errorMsg: ''
    }
  },

  methods: {
    handleLogin() {

      // ✅ 表单校验
      if (!this.username || !this.password) {
        this.errorMsg = "用户名和密码不能为空";
        return;
      }

      axios.post('http://127.0.0.1:8000/users/login_api/', {
        username: this.username,
        password: this.password
      })
      .then(res => {

        if (res.data.success) {

          // ✅ ⭐ 正确存储（关键！）
          sessionStorage.setItem('username', res.data.username)
          sessionStorage.setItem('role', res.data.role)

          // ✅ 清空错误信息
          this.errorMsg = ""

          // ✅ 跳转主页（必须和路由一致）
          this.$router.push('/home')

        } else {
          this.errorMsg = res.data.message || "登录失败"
        }

      })
      .catch(err => {
        console.error(err)
        this.errorMsg = "请求失败，请检查后端服务"
      });
    }
  }
}
</script>

<style scoped>
.login-wrapper {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #f0f2f5;
}

.login-card {
  width: 380px;
  background: white;
  padding: 40px 30px;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.1);
  text-align: center;
}

.title {
  margin-bottom: 30px;
  color: #001529;
}

.input-group {
  text-align: left;
  margin-bottom: 20px;
}

.input-group label {
  display: block;
  margin-bottom: 6px;
  font-size: 14px;
  color: #595959;
}

.input-group input {
  width: 100%;
  padding: 10px 12px;
  border-radius: 6px;
  border: 1px solid #d9d9d9;
  outline: none;
}

.input-group input:focus {
  border-color: #1890ff;
}

.login-btn {
  width: 100%;
  padding: 10px 0;
  background: #1890ff;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 16px;
}

.login-btn:hover {
  background: #40a9ff;
}

.error-msg {
  margin-top: 15px;
  color: red;
}
</style>