"""
URL configuration for HealtTrack project.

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
# project/urls.py

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from riwayat.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('riwayat/', include('riwayat.urls')), # Ganti dengan nama app kamu
    path('accounts/', include('django.contrib.auth.urls')),
    path('', dashboard, name='dashboard'),
    
]




