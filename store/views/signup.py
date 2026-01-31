from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from store.models.customer import Customer
from django.views import View
from django.core.mail import send_mail
from django.conf import settings


class Signup(View):
    def get(self, request):
        return render(request, 'signup.html')

    def post(self, request):
        postData = request.POST
        first_name = postData.get('firstname')
        last_name = postData.get('lastname')
        phone = postData.get('phone')
        email = postData.get('email')
        password = postData.get('password')
        # validation
        value = {
            'first_name': first_name,
            'last_name': last_name,
            'phone': phone,
            'email': email
        }
        error_message = None

        customer = Customer(first_name=first_name,
                            last_name=last_name,
                            phone=phone,
                            email=email,
                            password=password)
        error_message = self.validateCustomer(customer)

        if not error_message:
            print(first_name, last_name, phone, email, password)
            customer.password = make_password(customer.password)
            customer.register()
            self.send_message(email) 
            return redirect('homepage')
        
        else:
            data = {
                'error': error_message,
                'values': value
            }
            return render(request, 'signup.html', data)

  
        

    def validateCustomer(self, customer):
        error_message = None
        if (not customer.first_name):
            error_message = "First Name Required !!"
        elif len(customer.first_name) < 4:
            error_message = 'First Name must be 4 char long or more'
        elif not customer.last_name:
            error_message = 'Last Name Required'
        elif len(customer.last_name) < 4:
            error_message = 'Last Name must be 4 char long or more'
        elif not customer.phone:
            error_message = 'Phone Number required'
        elif len(customer.phone) < 10:
            error_message = 'Phone Number must be 10 char Long'
        elif len(customer.password) < 6:
            error_message = 'Password must be 6 char long'
        elif len(customer.email) < 5:
            error_message = 'Email must be 5 char long'
        elif customer.isExists():
            error_message = 'Email Address Already Registered..'
        # saving

        return error_message

    def send_message(self, email):
        subject = "Thank You for Joining Backed Artifacts!"
        message = "On behalf of the entire team at Backed Artifacts, I want to extend a warm and heartfelt thank you for signing up on our website. We're absolutely thrilled to welcome you to our community of cake enthusiasts and connoisseurs!"
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [email]  # List of email addresses to send the message

        try:
            send_mail(subject, message, from_email, recipient_list)
            print("Email sent successfully!")
        except Exception as e:
            print("An error occurred while sending the email:", e)



