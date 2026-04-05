from django.urls import path
from . import views

urlpatterns = [
    path("login_api/", views.login_api),
    path("logout_api/", views.logout_api),
]