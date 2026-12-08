from django.shortcuts import render, redirect, get_object_or_404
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
    if hasattr(request.user, 'manager'):
        if request.method == "POST":
            code = request.POST.get('code')
            name = request.POST.get('name')
            price = request.POST.get('price')
            discount = request.POST.get('discount')
            Category = request.POST.get('category')
            if code and name and price and discount and Category:
                Food.objects.create(
                    code = code,
                    name = name,
                    price = price,
                    discount = discount,
                    Category = Category,
                )
                return render(request, '', {'alert':'Food item is added and available'})
        return render(request, '')
    return render(request, '', {'error':'Only Manager has the access'})

@login_required
def FoodPresent(request,code):
    food = get_object_or_404(Food,code=code)
    if food:
        if food.availibility:
            return render(request, '',{'error':'Food Item is already Available'})
        else:
            food.availibility = True
            return render(request, '',{'alert':'This food is now available'})
    return render(request,'',{'error':'Food Not Found!'})

@login_required
def FoodAbsent(request,code):
    food = get_object_or_404(Food,code=code)
    if food:
        if not food.availibility:
            return render(request, '',{'error':'Food Item is already not Available'})
        else:
            food.availibility = False
            return render(request, '',{'alert':'This food is now not available'})
    return render(request,'',{'error':'Food Not Found!'})

def FoodList(request):
    cat = Category.objects.all()
    food = Food.objects.all()
    return render(request, '', {'food':food, 'cat':cat})