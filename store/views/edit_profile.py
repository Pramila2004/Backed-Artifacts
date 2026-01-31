from django.views import  View
from django.shortcuts import render,redirect
from store.forms import CustomerForm
from store.models.customer import Customer
from django.contrib.auth.models import User

class Edit_profile(View):
    def get(self, request):
        customer_id = request.session.get('customer')
        if customer_id and customer_id != 'null':
            customer = Customer.objects.get(pk=customer_id)
            return render(request, 'edit_profile.html', {'customer': customer})
        else:
            return redirect('login')  # Redirect to login if user is not logged in


    def post(self, request):
        # customer_id = request.session.get('customer')
        # customer = Customer.objects.get(customer_id)
        # form = CustomerForm(request.POST, instance=customer)
        # if form.is_valid():
        #     form.save()
        #     return redirect('profile')  # Redirect to profile page after successful update
        # else:
        #     form = CustomerForm(instance=customer)
        # return render(request, 'edit_profile.html', {'form': form})



        customer_id = request.session.get('customer')
        error=None
        # customer=Customer.objects.get(customer_id)
        # first_name = request.POST.get('first_name')
        # last_name = request.POST.get('last_name')
        # email = request.POST.get('email')
        # phone = request.POST.get('phone')

        # usr.first_name=first_name
        # usr.last_name=last_name
        # usr.email=email
        # usr.phone=phone
        
        # usr.save()
        # error="Profile Updated"

        if customer_id and customer_id != 'null':
            customer = Customer.objects.get(pk=customer_id)
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            email = request.POST.get('email')
            phone = request.POST.get('phone')

            # Update customer in database
            customer.first_name = first_name
            customer.last_name = last_name
            customer.email = email
            customer.phone = phone

            print("Updated data : ")
            print(customer.first_name)
            print(customer.last_name)
            print(customer.email)
            print(customer.phone)
            print(customer.id)

            customer.save()
           
            # Update session with new customer details
            request.session['customer'] = str(customer_id)
            return redirect('profile')
        else:
            return redirect('login')

