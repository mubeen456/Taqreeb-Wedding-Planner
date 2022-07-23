from django.shortcuts import render, redirect
from django.contrib import messages, auth
from .models import Booking
from django.utils.datastructures import MultiValueDictKeyError

# Create your views here.

def payment(request):
    if request.method == 'POST':
        try:
            first_name = request.POST['first_name']
        except MultiValueDictKeyError:
            first_name = False
        try:
            last_name = request.POST['last_name']
        except MultiValueDictKeyError:
            last_name = False
        venue_id = request.POST['venue_id']
        venue_title = request.POST['venue_title']
        user_id = request.POST['user_id']
        # first_name = request.POST['first_name']
        # last_name = request.POST['last_name']
        city = request.POST['city']
        guests = request.POST['city']
        state = request.POST['state']
        email = request.POST['email']
        phone = request.POST['phone']
        created_date = request.POST['created_date']
        amount = request.POST['amount']

        booking = Booking(venue_id=venue_id, venue_title=venue_title, user_id=user_id, first_name=first_name,
        last_name=last_name, city=city, guests=guests, state=state, email=email, phone=phone, created_date=created_date, amount=amount)

        booking.save()
        messages.success(request, 'Thankyou for booking. we will get back to you soon !')
        return redirect('/'+venue_id)

        