from django.urls import path
from . import views


urlpatterns = [
    path('Customer_Registration/', views.CustomerRegister, name='Customer_register'),
    path('Customer_Login/', views.CustomerLogin, name='Customer_login'),
    path('Logout/', views.CommonLogout, name='CommonLogout'),
    path('Rider_Registration/', views.RiderRegister, name='Rider_register'),
    path('Rider_Login/', views.RiderLogin, name='Rider_login'),
    path('manager/register/', views.ManagerRegister, name='Manager_register'),
    path('manager/login/', views.ManagerLogin, name='Manager_login'),
    path('customer/profile/', views.CustomerProfile, name='CustomerProfile'),
    path('rider/profile/', views.RiderProfile, name='RiderProfile'),
    path('manager/profile/', views.ManagerProfile, name='ManagerProfile'),
    path('edit-profile/', views.EditProfile, name='EditProfile'),
]