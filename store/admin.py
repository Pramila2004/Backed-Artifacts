from django.contrib import admin
from .models.product import Product
from .models.category import Category
from .models.customer import Customer
from .models.orders import Order
from .models.feedback import Feedback


class AdminProduct(admin.ModelAdmin):
    list_display = ['name', 'price', 'category']

# class AdminCustomer(admin.ModelAdmin):
#     list_display = ['first_name', 'last_name', 'email','mobile']

class AdminOrder(admin.ModelAdmin):
    list_display = ['product', 'quantity', 'price','address','phone','date','status']


class AdminCategory(admin.ModelAdmin):
    list_display = ['name']

class AdminFeedback(admin.ModelAdmin):
    list_display = ['name','email','subject','massage']


# Register your models here.
admin.site.register(Product, AdminProduct)
admin.site.register(Category , AdminCategory)
admin.site.register(Customer )
admin.site.register(Order,AdminOrder )
admin.site.register(Feedback,AdminFeedback )
