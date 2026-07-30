from django.urls import path
from . import views

app_name = "blocks"

urlpatterns = [
    path("", views.home, name="home"),
    path("my-blocks/", views.my_blocks, name="my_blocks"),
    path("about/", views.about, name="about"),
    path("<int:block_id>/", views.detail, name="detail"),
]