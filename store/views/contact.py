from django.shortcuts import render ,redirect
from django.views import  View
from store.models.feedback import Feedback

class Contact(View):
    
    def get(self , request):
        return render(request,'contact.html')
        

    def post(self , request):
        postData = request.POST
        name = postData.get('name')
        email = postData.get('email')
        subject = postData.get('subject')
        massage = postData.get('massage')
        
        

        feedback = Feedback(name=name,
                            email=email,
                            subject=subject,
                            massage=massage)
        
        
        feedback.savefeedback()
        return redirect('contact')

       
