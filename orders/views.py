from django.shortcuts import render, redirect
from django.contrib import messages, auth
from .models import Order
# from django.utils.datastructures import MultiValueDictKeyError

# Create your views here.

def payment(request):
    if request.method == 'POST':
        # try:
        #     first_name = request.POST['first_name']
        # except MultiValueDictKeyError:
        #     first_name = False
        # try:
        #     last_name = request.POST['last_name']
        # except MultiValueDictKeyError:
        #     last_name = False
        service_id = request.POST['service_id']
        title = request.POST['title']
        user_id = request.POST['user_id']
        vendor_id = request.POST['vendor_id']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        city = request.POST['city']
        # guests = request.POST['guests']
        state = request.POST['state']
        email = request.POST['email']
        phone = request.POST['phone']
        # event_date = request.POST['event_date']
        amount = request.POST['amount']
        # total_amount = int(guests)*int(amount)
        

        order = Order(service_id=service_id, title=title, user_id=user_id, vendor_id=vendor_id, first_name=first_name,
        last_name=last_name, city=city, state=state, email=email, phone=phone, 
        amount=amount)

        order.save()
        messages.success(request, 'Thankyou for booking. we will get back to you soon !')
        return redirect('/services/'+service_id)