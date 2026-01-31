from django.db import  models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator

class Customer(models.Model):
    user=models.OneToOneField(User , on_delete=models.CASCADE,null=True,blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    password = models.CharField(max_length=500)

    def register(self):
        self.save()

    @staticmethod
    def get_customer_by_email(email):
        try:
            return Customer.objects.get(email=email)
        except:
            return False
    def get_customer_by_id(id):
        try:
            return Customer.objects.get(id=id)
        except:
            return False


    def isExists(self):
        if Customer.objects.filter(email = self.email):
            return True

        return  False


