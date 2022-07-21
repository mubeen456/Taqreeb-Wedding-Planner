from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about', views.about, name='about'),
    path('services', views.services, name='services'),
    path('testimonials', views.testimonials, name='testimonials'),
    path('photos', views.photos, name='photos'),
    path('contact', views.contact, name='contact'),
    path('venues', views.venues, name='venues'),
    path('<int:id>', views.venue_detail, name='venue_detail'),
    path('search', views.search, name='search'),
]
