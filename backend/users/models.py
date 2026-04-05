from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', '学生'),
        ('teacher', '教师'),
        ('admin', '管理员'),
    )

    # 隐藏默认的姓名字段，不影响原有功能
    first_name = None
    last_name = None

    # 新增单个姓名字段（你要的效果）
    name = models.CharField("姓名", max_length=150, blank=True)

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='student'
    )

    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.username

    # 你原来的 save 方法，完全不动
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)