"""
URL configuration for develas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add an import:  from urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add an import:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from vagas import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("sobre/", views.sobre, name="sobre"),
    path("vagas/", views.mural, name="mural"),
    path("vagas/<int:vaga_id>/", views.detalhe, name="detalhe"),
    path("mentoras/", views.mentoras, name="mentoras"),
    path("contato/", views.contato, name="contato"),
    path("entrar/", auth_views.LoginView.as_view(), name="entrar"),
    path("sair/", auth_views.LogoutView.as_view(), name="sair"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("minha-area/", views.minha_area, name="minha_area"),
    path("equipe/", views.equipe, name="equipe"),
]

# Com o DEBUG ligado, o próprio Django entrega as fotos enviadas.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)