from ast import keyword
import imp
from django.contrib import messages, auth
from django.contrib.auth.models import User
from django.shortcuts import redirect, render, get_object_or_404
from .models import Contact, Team, Venue, Photographer, Service, Review, Image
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
    reviews = Review.objects.all().filter(is_featured=True)
    data = {
        'reviews' : reviews,
    }
    return render(request, 'pages/testimonials.html', data)

def photos(request):
    images = Image.objects.all().filter(is_featured=True)
    data = {
        'images' : images,
    }
    return render(request, 'pages/photos.html', data)

def contact(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        phone = request.POST['phone']
        message = request.POST['message']

        contact = Contact(name=name, email=email, subject=subject, phone=phone, message=message)
        contact.save()
        messages.success(request, 'Thankyou for contacting us. we will get back to you soon !')
        return redirect('contact')
    return render(request, 'pages/contact.html')

def venues(request):
    venues = Venue.objects.order_by('-created_date').filter(is_featured=True)
    paginator = Paginator(venues, 4)
    page = request.GET.get('page')
    paged_vanues = paginator.get_page(page)
    city_search = Venue.objects.values_list('city', flat=True).distinct()
    state_search = Venue.objects.values_list('state', flat=True).distinct()
    guests_search = Venue.objects.values_list('guests', flat=True).distinct()
    data = {
        'venues' : paged_vanues,
        'city_search' : city_search,
        'state_search' : state_search,
        'guests_search' : guests_search,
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
    city_search = Venue.objects.values_list('city', flat=True).distinct()
    state_search = Venue.objects.values_list('state', flat=True).distinct()
    guests_search = Venue.objects.values_list('guests', flat=True).distinct()
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            venues = venues.filter(description__icontains=keyword)

    if 'city' in request.GET:
        city = request.GET['city']
        if city:
            venues = venues.filter(city__iexact=city)

    if 'state' in request.GET:
        state = request.GET['state']
        if state:
            venues = venues.filter(state__iexact=state)
    
    if 'guests' in request.GET:
        guests = request.GET['guests']
        if guests:
            venues = venues.filter(guests__iexact=guests)

    if 'min_price_per_plate' in request.GET:
        min_price_per_plate = request.GET['min_price_per_plate']
        max_price_per_plate = request.GET['max_price_per_plate']
        if max_price_per_plate:
           venues = venues.filter(price_per_plate__gte=min_price_per_plate, price_per_plate__lte=max_price_per_plate)
    data = {
        'venues' : venues,
        'city_search' : city_search,
        'state_search' : state_search,
        'guests_search' : guests_search,
    }
    return render(request, 'pages/search.html', data)