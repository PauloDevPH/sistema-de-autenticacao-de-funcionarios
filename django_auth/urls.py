"""
URL configuration for django_auth project.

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
from django.contrib import admin
from django.urls import path, include
from funcionarios.views import home_publica, PainelFuncionarioView, PerfilFuncionarioView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_publica, name='home'), # Página inicial pública
    path('painel/', PainelFuncionarioView.as_view(), name='painel_geral'), # Área restrita
    path('perfil/', PerfilFuncionarioView.as_view(), name='perfil'), # Perfil restrito
    path('', include('usuarios.urls')), # Puxa o Login/Logout do professor
]