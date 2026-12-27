from django.urls import path
from . import views

urlpatterns = [
    path("", views.order_list_views, name="order_list_views"),
    path('buy/', views.order_from, name="order_list"),
]