<template>
  <div>
    <h2>📤 提交作业</h2>

    <p>作业ID：{{ id }}</p>

    <input type="file" @change="handleFile" />

    <br/><br/>

    <button @click="submit">提交</button>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: "Upload",
  props: ['id'],

  data() {
    return {
      file: null
    }
  },

  methods: {
    handleFile(e) {
      this.file = e.target.files[0]
    },

    submit() {
      if (!this.file) {
        alert("请选择文件")
        return
      }

      let formData = new FormData()
      formData.append("homework_id", this.id)
      formData.append("file", this.file)

      axios.post('http://127.0.0.1:8000/homework/submit/', formData)
        .then(() => {
          alert("提交成功")

          // ⭐ 返回首页
          this.$router.push('/home')
        })
        .catch(err => {
          console.error(err)
        })
    }
  }
}
</script>