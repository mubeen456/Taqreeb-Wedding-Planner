from django.shortcuts import render, redirect
from django.contrib import messages, auth
from .models import Booking

# Create your views here.

def payment(request):
    if request.method == 'POST':
        venue_id = request.POST['venue_id']
        venue_title = request.POST['venue_title']
        user_id = request.POST['user_id']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        city = request.POST['city']
        state = request.POST['state']
        email = request.POST['email']
        phone = request.POST['phone']
        event_date = request.POST['event_date']
        amount = request.POST['amount']

        booking = Booking(venue_id=venue_id, venue_title=venue_title, user_id=user_id, first_name=first_name,
        last_name=last_name, city=city, state=state, email=email, phone=phone, event_date=event_date, amount=amount)

        booking.save()
        messages.success(request, 'Thankyou for booking. we will get back to you soon !')
        return redirect('/'+venue_id)

        