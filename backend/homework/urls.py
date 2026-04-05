from django.urls import path
from . import views

urlpatterns = [
    path("submit/", views.submit_homework),
    path("list_all/", views.homework_list_api),
    path("status/", views.submission_status_api),
    path("chart/<int:homework_id>/", views.score_chart_api),
]