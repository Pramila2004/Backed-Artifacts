from django.contrib import admin
from django.urls import path


from .views.home import Index , store
from .views.signup import Signup
from .views.profile import profile
from .views.edit_profile import Edit_profile
from .views.login import Login , logout
from .views.about import About
from .views.menu import Menu
from .views.contact import Contact
from .views.team import Team
from .views.cart import Cart
from .views.checkout import CheckOut
from .views.orders import OrderView
from .middlewares.auth import  auth_middleware


urlpatterns = [
    path('', Index.as_view(), name='homepage'),
    path('store', store , name='store'),

    path('signup', Signup.as_view(), name='signup'),
    path('login', Login.as_view(), name='login'),
    path('about', About.as_view(), name='about'),
    path('menu', Menu.as_view(), name='menu'),
    path('team', Team.as_view(), name='team'),
    path('contact', Contact.as_view(), name='contact'),
    path('profile', profile, name='profile'),
    path('edit_profile', Edit_profile.as_view(), name='edit_profile'),
    path('logout', logout , name='logout'),
    path('cart', auth_middleware(Cart.as_view()) , name='cart'),
    path('check-out', CheckOut.as_view() , name='checkout'),
    path('orders', auth_middleware(OrderView.as_view()), name='orders'),
]
