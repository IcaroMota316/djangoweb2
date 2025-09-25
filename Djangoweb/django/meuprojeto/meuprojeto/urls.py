"""
URL configuration for meuprojeto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import  path
from app1 import views  # ✅ CORRIGIDO

urlpatterns = [
    path('', views.lista_pessoas, name='lista_pessoas'),
    path('adicionar/', views.adicionar_pessoa, name='adicionar_pessoa'),
    path('excluir/<int:pessoa_id>/', views.excluir_pessoa, name='excluir_pessoa'),
    path('editar_pontos/<int:pessoa_id>/', views.editar_pontos, name='editar_pontos'),
    path('editar/<int:pessoa_id>/', views.editar_pessoa, name='editar_pessoa'),
    path('cadastro/desbravador/', views.cadastro_desbravador, name='cadastro_desbravador'),
    path('cadastro/diretor/', views.cadastro_diretor, name='cadastro_diretor'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # rotas privadas
    path('lista_pessoas/', views.lista_pessoas, name='lista_pessoas'),  # só diretores
    path('perfil/', views.perfil, name='perfil'),  # só desbravadores
]
