from django.urls import path
from . import views
urlpatterns = [
    path('usuarios/', views.vista_usuario, name="usuarios"),
    path('login/', views.login, name="login")
]
