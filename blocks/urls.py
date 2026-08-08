from django.urls import path
from . import views

app_name = 'blocks'

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('my-blocks/', views.my_blocks, name='my_blocks'),
    path('about/', views.about, name='about'),
    path('block/<int:block_id>/', views.detail, name='detail'),
]