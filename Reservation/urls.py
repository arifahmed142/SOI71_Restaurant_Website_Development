from django.urls import path
from . import views

urlpatterns = [
    path('ReserveSeat/', views.MyReservations, name='Reservation'),
    path('AcceptReservation/<str:code>/', views.AcceptReservation, name='AcceptReservation'),
    path('RejectReservation/<str:code>/', views.RejectReservation, name='RejectReservation'),
    path('manager-reservations/', views.ManagerReservations, name='ManagerReservations'),
]