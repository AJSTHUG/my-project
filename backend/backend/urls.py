from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # 作业模块
    path("homework/", include("homework.urls")),

    # 查重模块
    path("similarity/", include("similarity.urls")),

    path("users/", include("users.urls")),  # ✅ 新增
]