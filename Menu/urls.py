from django.urls import path
from . import views

urlpatterns = [
    path('',views.FoodList, name='Home'),
    path('ManagerDashboard/', views.ManagerDashboard, name='ManagerDashboard'),
    path('AddFood/',views.AddFood, name='AddFood'),
    path('Status_Shuffle/<int:id>/', views.availability, name='Availability'),
    path('food/<int:food_id>/', views.FoodDetails, name='FoodDetails'),
    path('food/<int:food_id>/update/', views.UpdateFoodDetails, name='UpdateFoodDetails'),
    path('add-cart/<int:code>/', views.AddCart, name='AddCart'),
    path('Category-sorting/<int:code>/', views.categoryview, name='CatDetails'),
    path('Search/', views.search, name='Search'),
    path('ManagerHistory/', views.ManagerHistory, name='ManagerHistory' )
]