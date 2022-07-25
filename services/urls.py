from django.urls import path
from . import views
urlpatterns = [
     path('services', views.services, name='services'),
     path('<int:id>', views.service_detail, name='service_detail'),
]