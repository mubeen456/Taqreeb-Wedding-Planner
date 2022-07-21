from ast import keyword
import imp
from django.shortcuts import render, get_object_or_404
from .models import Team, Venue, Photographer, Service
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator

# Create your views here.

def home(request):
    teams = Team.objects.all()
    featured_venues = Venue.objects.order_by('-created_date').filter(is_featured=True)
    featured_photographers = Photographer.objects.order_by('-created_date').filter(is_featured=True)
    city_search = Venue.objects.values_list('city', flat=True).distinct()
    state_search = Venue.objects.values_list('state', flat=True).distinct()
    guests_search = Venue.objects.values_list('guests', flat=True).distinct()
    data = {
        'teams' : teams,
        'featured_venues' : featured_venues,
        'featured_photographers' : featured_photographers,
        'city_search' : city_search,
        'state_search' : state_search,
        'guests_search' : guests_search,
    }
    return render(request, 'pages/home.html', data)

def about(request):
    teams = Team.objects.all()
    data = {
        'teams' : teams,
    }
    return render(request, 'pages/about.html', data)

def services(request):
    services = Service.objects.all()
    data = {
        'services' : services,
    }
    return render(request, 'pages/services.html', data)

def testimonials(request):
    return render(request, 'pages/testimonials.html')

def photos(request):
    return render(request, 'pages/photos.html')

def contact(request):
    return render(request, 'pages/contact.html')

def venues(request):
    venues = Venue.objects.order_by('-created_date').filter(is_featured=True)
    paginator = Paginator(venues, 4)
    page = request.GET.get('page')
    paged_vanues = paginator.get_page(page)
    data = {
        'venues' : paged_vanues,
    }
    return render(request, 'pages/venues.html', data)

def venue_detail(request, id):
    single_venue = get_object_or_404(Venue, pk=id)
    data = {
        'single_venue' : single_venue,
    }
    return render(request, 'pages/venue_detail.html', data)

def search(request):
    venues = Venue.objects.order_by('-created_date')
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            venues = venues.filter(description__icontains=keyword)
    data = {
        'venues' : venues,
    }
    return render(request, 'pages/search.html', data)