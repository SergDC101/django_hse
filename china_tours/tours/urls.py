from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='main'),
    path('tour_manage/', views.tour_manage, name='tour_manage'),
    path('tour_sign_up/<int:tour_id>/', views.tour_sign_up, name='tour_sign_up'),
    path('tour_add/', views.tour_add, name='tour_add'),
    path('app/', views.app, name='app'),
    path('tour_delete/<int:tour_id>/', views.tour_delete, name='tour_delete'),
    path('tour_edit/<int:tour_id>/', views.tour_edit, name='tour_edit'),
    path('tour_about/<int:tour_id>/', views.tour_about, name='tour_about'),
]
