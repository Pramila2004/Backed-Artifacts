from django.shortcuts import render 
from django.views import  View



class Team(View):
    
    def get(self , request):
        
        return render(request, 'team.html')
           
    
        

    def post(self , request):
        pass

