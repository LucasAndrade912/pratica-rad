from django.urls import path

from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contato/<str:telefone>", views.contato, name="contato"),
    path("info/", views.info, name="info")
]
