from django.urls import path
from . import views

urlpatterns = [
    path('', views.register_visitor, name='register'),
    path('pending/', views.pending_visitors, name='pending_visitors'),
    path('approve/<int:pk>/', views.approve_visitor, name='approve'),
    path('reject/<int:pk>/', views.reject_visitor, name='reject'),
    path('exit/<int:pk>/', views.visitor_exit, name='exit'),
    path('report/', views.report, name='report'),
]