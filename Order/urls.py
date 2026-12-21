from django.urls import path
from . import views

urlpatterns = [
    path('view-cart/', views.ViewCart, name='ViewCart'),
    path('delete-cart/<int:cart_id>/', views.DeleteCart, name='DeleteCart'),
    path('confirm-order/', views.ConfirmOrder, name='ConfirmOrder'),
    path('my-orders/', views.MyOrders, name='MyOrders'),
    path('reject-order/<int:code>/', views.RejectOrder, name='RejectOrder'),
    path('accept-order/<int:code>/', views.AcceptOrder, name='AcceptOrder'),
    path('acceptdelivery/<int:code>/', views.AcceptDelivery, name='AcceptDelivery'),
    path('rider-delivery', views.RiderDelivery, name='RiderDelivery'),
    path('Order_Delivered/<int:code>', views.delivered, name='Delivered'),
    path('Pending_Orders/', views.OrderRequests, name='OrderRequests' )
]