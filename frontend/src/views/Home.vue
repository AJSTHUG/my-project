<template>
  <div>

    <h2>📚 作业列表</h2>

    <el-row :gutter="20">
      <el-col :span="8" v-for="hw in homeworkList" :key="hw.id">
        <el-card>

          <h3>{{ hw.title }}</h3>

          <p>
            状态：
            <span v-if="hw.submitted" style="color:green">已提交</span>
            <span v-else style="color:red">未提交</span>
          </p>

          <el-button size="small" @click="goChart(hw.id)">
            查看成绩
          </el-button>

          <el-button
            v-if="role==='student'"
            size="small"
            type="primary"
            :disabled="hw.submitted"
            @click="goUpload(hw.id)"
          >
            提交
          </el-button>

        </el-card>
      </el-col>
    </el-row>

  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      homeworkList: [],
      role: ''
    }
  },
  mounted() {
    this.role = sessionStorage.getItem('role')
    this.getHomework()
  },
  methods: {
    getHomework() {
      axios.get('http://127.0.0.1:8000/homework/status/')
        .then(res => {
          this.homeworkList = res.data.data
        })
    },
    goChart(id) {
      this.$router.push(`/score/${id}`)
    },
    goUpload(id) {
      this.$router.push(`/upload/${id}`)
    }
  }
}
</script>