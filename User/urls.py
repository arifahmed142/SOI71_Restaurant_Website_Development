from django.urls import path
from . import views


urlpatterns = [
    path('Customer_Registration/', views.CustomerRegister, name='Customer_registration'),
    path('Customer_Login', views.CustomerLogin, name='Customer_login'),
    path('Logout/', views.CommonLogout, name='Logout'),
    path('Rider_Registration', views.RiderRegister, name='Rider_registration'),
    path('Rider_Login', views.RiderLogin, name='Rider_login')
]