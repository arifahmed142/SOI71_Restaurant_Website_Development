from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Category, Food

# Create your views here.

@login_required
def AddCategory(request):
    category = Category.objects.all()
    if hasattr(request.user, 'manager'):
        if request.method == "POST":
            code = request.POST.get('code')
            title = request.POST.get('title')
            if Category.objects.filter(code = code).exists():
                return render(request, 'addCategory.html', {'error':'Category Code Already Exist!'})
            Category(
                code = code,
                title = title
            )
            Category.save()
            return render(request, 'addCategory.html', {'category':category})
        
    return render(request, 'addCategory.html', {'category':category})


@login_required
def AddFood(request):
    food = Food.object.all()
    if hasattr(request.user, 'manager'):
        if request.method == "POST":
            code = request.POST.get('code')
            name = request.POST.get('name')
            price = request.POST.get('price')
            size = request.POST.get('size')
            availibility = request.POST.get('availibility')
            discount = request.POST.get('discount')
            Category = request.POST.get('category')

            if code and name and price and size and availibility and discount and Category:
                if Food.objects.filter(code = code).exits():
                    