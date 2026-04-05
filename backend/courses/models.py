from django.db import models

# 课程表
class Course(models.Model):
    name = models.CharField(max_length=100)  # 课程名称
    teacher = models.CharField(max_length=50)  # 任课教师
    description = models.TextField(blank=True)  # 课程介绍
    created_at = models.DateTimeField(auto_now_add=True)  # 创建时间

    def __str__(self):
        return self.name