from django.db import  models
from django.contrib.auth.models import User


class Feedback(models.Model):
    
    name = models.CharField(max_length=50)
    subject = models.CharField(max_length=200)
    email = models.EmailField()
    massage= models.CharField(max_length=500 )
   

    def savefeedback(self):
        self.save()

 
