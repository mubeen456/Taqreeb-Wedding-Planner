from django.shortcuts import render, redirect
from django.contrib import messages, auth
from .models import Order
# from django.utils.datastructures import MultiValueDictKeyError

# Create your views here.

def payment(request):
    if request.method == 'POST':

        service_id = request.POST['service_id']
        title = request.POST['title']
        user_id = request.POST['user_id']
        vendor_id = request.POST['vendor_id']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        city = request.POST['city']
        state = request.POST['state']
        email = request.POST['email']
        phone = request.POST['phone']
        amount = request.POST['amount']
        

        order = Order(service_id=service_id, title=title, user_id=user_id, vendor_id=vendor_id, first_name=first_name,
        last_name=last_name, city=city, state=state, email=email, phone=phone, 
        amount=amount)

        order.save()
        messages.success(request, 'Thankyou for booking. we will get back to you soon !')
        return redirect('/services/'+service_id)

def delete_order(request, id):
    order = Order.objects.get(id=id)
    try:
        order.delete()
        messages.success(request, "Order Canceled successfully.")
        return redirect('dashboard')
    except:
        messages.error(request, "Something went wrong.")
        return redirect('dashboard')