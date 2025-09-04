# urls.py

from django.urls import path
from .views import (
    tracker_list, tracker_create, tracker_update, tracker_delete, register,
)
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Tracker
    path('', tracker_list, name='tracker_list'),
    path('create/', tracker_create, name='tracker_create'),
    path('<int:pk>/', tracker_update, name='tracker_update'),
    path('<int:pk>/delete/', tracker_delete, name='tracker_delete'),
    path('register/', register, name='register'),
    path('logout/', auth_views.LogoutView.as_view(), name="logout"),
]


