from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from Order.models import Cart, MyCart
from .models import Category, Food
from Order.models import Order
from User.models import Customer
from django.http import JsonResponse
from django.views.decorators.http import require_POST

# Create your views here.


@login_required
@require_POST
def AddCart(request, code):
    if not hasattr(request.user, 'customer'):
        messages.error(request, 'Only customers can add food to cart.')
        return redirect('Home')

    customer = request.user.customer
    food = get_object_or_404(Food, id=code)

    mycart, created = MyCart.objects.get_or_create(
        customer=customer
    )

    cart, created = Cart.objects.get_or_create(
        mycart=mycart,
        food=food,
        defaults={'quantity': 1}
    )

    if not created:
        cart.quantity += 1
        cart.save()

    messages.success(request, 'Food added to your cart successfully!')
    return redirect('ViewCart')


@login_required
def AddFood(request):
    if hasattr(request.user, 'manager'):

        if request.method == "POST":

            name = request.POST.get('name', '').strip()
            price = request.POST.get('price')
            discount = request.POST.get('discount', 0)
            category_title = request.POST.get('category', '').strip()
            photo = request.FILES.get('photo')
            availibility = request.POST.get('availibility') == 'True'

            if Food.objects.filter(name = name).exists():
                food = Food.objects.get_or_create(name = name)
                food.availibility = True
                return render(request, 'Dashboard.html', {
                    'error': 'This item already exists!'
                })


            if not name or not price or not category_title:
                return render(request, 'Dashboard.html', {
                    'error': 'Please fill in all required fields!'
                })

            try:
                price = float(price)
                discount = int(discount)

                if price < 0 or discount < 0 or discount > 100:
                    raise ValueError

            except ValueError:
                return render(request, 'Dashboard.html', {
                    'error': 'Please enter a valid price and discount!'
                })

            # Find existing category or create a new one
            category = Category.objects.filter(
                title__iexact=category_title
            ).first()

            if not category:
                category = Category.objects.create(
                    title=category_title
                )

            # Create food
            Food.objects.create(
                name=name,
                price=price,
                discount=discount,
                category=category,
                photo=photo,
                availibility=availibility
            )

            return render(request, 'Dashboard.html', {
                'alert': 'Food item added successfully!'
            })

        return render(request, 'Dashboard.html')

    return render(request, 'Dashboard.html', {
        'error': 'Only Manager has access!'
    })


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
    cats = Category.objects.all()
    foods = Food.objects.all()
    orders = Order.objects.filter(status = 'Pending')
    OrderRequest = 0
    for order in orders:
        OrderRequest += 1
    return render(request, 'Homepage.html', {'foods':foods, 'cats':cats,'OrderRequest':OrderRequest})


@login_required
def ManagerDashboard(request):
    foods = Food.objects.all()
    categories = Category.objects.all()
    orders = Order.objects.filter(status = "Pending")

    context = {
        'foods': foods,
        'categories': categories,
        'orders': orders,
        'total_foods': foods.count(),
        'total_categories': categories.count(),
        'total_orders': orders.count(),
        'total_customers': Customer.objects.count(),
    }

    return render(request, 'Dashboard.html', context)


def availability(request,id):
    food = Food.objects.get(id = id)
    if food.availibility:
        food.availibility = False
    else:
        food.availibility = True
    food.save()
    return redirect('ManagerDashboard')


def FoodDetails(request, food_id):

    food = get_object_or_404(Food, id=food_id)

    is_manager = (
        request.user.is_authenticated
        and hasattr(request.user, 'manager')
    )

    return render(request, 'Food.html', {
        'food': food,
        'is_manager': is_manager
    })


@login_required
def UpdateFoodDetails(request, food_id):

    if not hasattr(request.user, 'manager'):
        return JsonResponse({
            'success': False,
            'message': 'Only managers can edit food details!'
        }, status=403)

    if request.method != 'POST':
        return JsonResponse({
            'success': False,
            'message': 'Invalid request method!'
        }, status=405)

    food = get_object_or_404(Food, id=food_id)

    name = request.POST.get('name', '').strip()
    discount = request.POST.get('discount')
    photo = request.FILES.get('photo')

    if not name:
        return JsonResponse({
            'success': False,
            'message': 'Food name cannot be empty!'
        }, status=400)


    if len(name) > 20:
        return JsonResponse({
            'success': False,
            'message': 'Food name cannot exceed 20 characters!'
        }, status=400)

    food.name = name

    food.discount = discount
    if photo:
        food.photo = photo

    food.save()

    return JsonResponse({
        'success': True,
        'message': 'Food details updated successfully!',
        'name': food.name,
        'discount' : food.discount,
        'photo_url': food.photo.url if food.photo else ''
    })

def categoryview(request, code):
    category = Category.objects.get(id=code)
    foods = Food.objects.filter(category=category)
    return render(request, 'Category.html', {'category':category,'foods':foods})

@login_required
def search(request):
    query = request.POST.get('search','').strip().lower()
    foods = Food.objects.filter(name__icontains=query)
    cats = Category.objects.all()
    return render(request, 'Homepage.html', {'foods':foods,'cats':cats})

@login_required
def ManagerHistory(request):
    orders = Order.objects.filter(status = 'Delivered')
    earnings = 0
    for order in orders:
        earnings += order.total
    return render(request, 'Manager/Orders.html', {'orders':orders,'earnings':earnings})
