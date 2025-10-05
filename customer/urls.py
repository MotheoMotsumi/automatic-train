from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.customer_list, name='customer-list'), 
    path('create/', views.customer_create, name='customer-create'),
    path('<int:pk>/', views.customer_detail, name='customer-detail'), 
]