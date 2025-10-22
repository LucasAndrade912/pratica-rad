from django.urls import path
from django.views.generic import RedirectView

from . import views

urlpatterns = [
    path("", RedirectView.as_view(pattern_name='home', permanent=False), name='blog_redirect'),
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contato/<str:telefone>", views.contato, name="contato"),
    path("info/", views.info, name="info"),
    
    # Autor URLs
    path('autores/', views.autor_list, name='autor_list'),
    path('autores/criar/', views.autor_create, name='autor_create'),
    path('autores/<int:pk>/editar/', views.autor_update, name='autor_update'),
    path('autores/<int:pk>/excluir/', views.autor_delete, name='autor_delete'),
    
    # Editora URLs
    path('editoras/', views.editora_list, name='editora_list'),
    path('editoras/criar/', views.editora_create, name='editora_create'),
    path('editoras/<int:pk>/editar/', views.editora_update, name='editora_update'),
    path('editoras/<int:pk>/excluir/', views.editora_delete, name='editora_delete'),
    
    # Livro URLs
    path('livros/', views.livro_list, name='livro_list'),
    path('livros/criar/', views.livro_create, name='livro_create'),
    path('livros/<int:pk>/editar/', views.livro_update, name='livro_update'),
    path('livros/<int:pk>/excluir/', views.livro_delete, name='livro_delete'),
    
    # Publica URLs
    path('publicacoes/', views.publica_list, name='publica_list'),
    path('publicacoes/criar/', views.publica_create, name='publica_create'),
    path('publicacoes/<int:pk>/editar/', views.publica_update, name='publica_update'),
    path('publicacoes/<int:pk>/excluir/', views.publica_delete, name='publica_delete'),
]

