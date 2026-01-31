
from django.views import  View
from django.shortcuts import render
from flask import redirect
from store.models.customer import *

def profile(request):
    customer = request.session.get('customer')
    customer= Customer.get_customer_by_id(customer)
    return render(request , 'profile.html', {'customer' : customer})

