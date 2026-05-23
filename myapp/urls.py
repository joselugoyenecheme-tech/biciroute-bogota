from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('mapa/', views.mapa, name='mapa'),
    path('calcular/', views.calcular_ruta, name="calcular_ruta"),

    path('registro/', views.registro, name="registro"),
    path('login/', views.login_custom, name="login"),
    path('logout/', auth_views.LogoutView.as_view(), name="logout"),
    path('dashboard/', views.dashboard, name="dashboard"),
path(
    'guardar-ruta/',
    views.guardar_ruta,
    name='guardar_ruta'
),
]
