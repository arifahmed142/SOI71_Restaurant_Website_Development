from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Cart, Order,MyCart

# Create your views here.
@login_required
def AddCart(request,code):
    if request.method == 'POST':
        if hasattr(request.user, 'Customer'):
            customer = request.user.customer
            food = get_object_or_404(code=code)
            mycart, created = MyCart.objects.get_or_create(customer=customer)
            cart, created = Cart.objects.get_or_create(mycart=mycart,food=food,defaults={'quantity': 1})
            if not created:
                cart.quantity += 1
                cart.save()
            return render(request, '',{'alert':'Successfully Carted this Item'})
        return render(request,'',{'error':'Only Customers can Cart'})

    return render(request, "")

def ViewCart(request):
    customer = request.user.customer
    mycart = MyCart.objects.filter(customer=customer)
    cart = Cart.objects.filter(mycart=mycart)
    return render(request, '',{'cart':cart})

def AddOrder(request):
    if request.method == 'POST':
        customer = request.user.customer
        mycart = MyCart.objects.get_or_create(customer=customer)
        cart = Cart.objects.filter(mycart=mycart)
        if not cart.exists():
            return render(request, '', {'error':'Cart is Empty'})
        order = Order.objects.create(
            customer = customer,
        )
        cart.update(
            mycart = None,
            order = order
        )
        return render(request, '', {'alert':'Sucessfully Requested an Order'})
    return render(request, '')

@login_required
def AcceptOrder(request,code):
    if hasattr(request.user,'manager'):
        order = Order.objects.filter(code=code)
        order.update(status = "Accepted")
        return render(request,'',{'alert':'Order Accepted'})
    return render(request,'',{'error':'Only manager can accept orders'})

@login_required
def RejectOrder(request,code):
    if hasattr(request.user,'manager'):
        order = Order.objects.filter(code=code)
        order.update(status = "Rejected")
        return render(request,'',{'alert':'Order Rejected'})
    return render(request,'',{'error':'Only manager can Reject orders'})

@login_required
def PendingOrders(request):
    order = Order.objects.filter(status = "Pending")
    return render(request, '',{'order':order})

@login_required
def AcceptedOrders(request):
    order = Order.objects.filter(status = "Accepted")
    return render(request, '',{'order':order})

@login_required
def RejectedOrders(request):
    order = Order.objects.filter(status = "Rejected")
    return render(request, '',{'order':order})