from django.urls import path
from . import views

urlpatterns = [

    # =====================
    # JSON接口（前后端用）
    # =====================
    path("report/<int:homework_id>/", views.similarity_report),

    # =====================
    # 查重报告列表页
    # =====================
    path("report_page/<int:homework_id>/", views.similarity_report_page),

    # =====================
    # 查重详情页 ⭐
    # =====================
    path("detail/<int:record_id>/", views.similarity_detail),
]