from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Prefetch
from Menu.models import Food
from .models import MyCart, Cart, Order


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
def ViewCart(request):
    if not hasattr(request.user, 'customer'):
        messages.error(request, 'Only customers can view the cart.')
        return redirect('Home')

    customer = request.user.customer

    mycart = MyCart.objects.filter(customer=customer).first()

    cart_items = []
    grand_total = 0

    if mycart:
        carts = Cart.objects.filter(mycart=mycart).select_related('food')

        for item in carts:
            unit_price = item.food.price * (100 - item.food.discount) / 100
            item_total = unit_price * item.quantity

            cart_items.append({
                'cart': item,
                'unit_price': unit_price,
                'item_total': item_total
            })

            grand_total += item_total

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'grand_total': grand_total
    })


@login_required
@require_POST
def DeleteCart(request, cart_id):
    if not hasattr(request.user, 'customer'):
        messages.error(request, 'Only customers can modify the cart.')
        return redirect('Home')

    customer = request.user.customer

    mycart = MyCart.objects.filter(customer=customer).first()

    if mycart:
        cart = get_object_or_404(
            Cart,
            id=cart_id,
            mycart=mycart
        )
        if cart.quantity == 1:
            cart.delete()
            messages.success(request, 'Food removed from your cart.')
        elif cart.quantity > 1:
            cart.quantity -= 1
            cart.save()
            messages.success(request, 'Food Decreased from your cart.')
        

    return redirect('ViewCart')


@login_required
@require_POST
def ConfirmOrder(request):
    if not hasattr(request.user, 'customer'):
        messages.error(request, 'Only customers can confirm orders.')
        return redirect('Home')

    customer = request.user.customer

    mycart = MyCart.objects.filter(customer=customer).first()

    if not mycart:
        messages.error(request, 'Your cart is empty.')
        return redirect('ViewCart')

    cart_items = Cart.objects.filter(mycart=mycart)

    if not cart_items.exists():
        messages.error(request, 'Your cart is empty.')
        return redirect('ViewCart')

    grand_total = 0
    for cart in cart_items:
        food = cart.food
        unit_price = food.price * (100 - food.discount) / 100
        item_total = unit_price * cart.quantity
        grand_total += item_total
    
    order = Order.objects.create(customer=customer,status='Pending',delivery=None,total = grand_total)
    cart_items.update(mycart=None,order=order)

    messages.success(request, 'Your order has been confirmed!')
    return redirect('ViewCart')


@login_required
def RejectOrder(request,code):
    if hasattr(request.user,'manager'):
        order = Order.objects.get(id=code)
        order.status = "Rejected"
        order.delivery = "Not Applied"
        order.save()
        return redirect('OrderRequests')
    return redirect('OrderRequests')


@login_required
def AcceptOrder(request,code):
    if hasattr(request.user,'manager'):
        order = Order.objects.get(id=code)
        order.status = "Accepted"
        order.save()
        return redirect('OrderRequests')
    return redirect('OrderRequests')



@login_required
def AcceptedOrders(request):
    order = Order.objects.filter(status = "Accepted")
    return render(request, '',{'order':order})

@login_required
def RejectedOrders(request):
    order = Order.objects.filter(status = "Rejected")
    return render(request, '',{'order':order})


@login_required
def MyOrders(request):

    if not hasattr(request.user, 'customer'):
        return redirect('Home')

    customer = request.user.customer

    orders = Order.objects.filter(customer=customer).prefetch_related(Prefetch('Cart_Order',queryset=Cart.objects.select_related('food'),to_attr='order_items')).order_by('-id')

    pending_orders = []
    Processed_orders = []
    delivered_orders = []

    for order in orders:
        items = []
        grand_total =  order.total
        for cart in order.order_items:
            food = cart.food
            unit_price = food.price * (100 - food.discount) / 100
            item_total = unit_price * cart.quantity
            items.append({'food': food,'quantity': cart.quantity,'unit_price': unit_price, 'item_total':item_total})
        order_data = {'order': order,'items': items,'grand_total': grand_total}

        if order.status == 'Pending' and not order.delivery:
            pending_orders.append(order_data)
        elif order.status == 'Delivered' and order.delivery:
            delivered_orders.append(order_data)
        elif order.status == 'Accepted' or order.status == 'Rejected':
            Processed_orders.append(order_data)

    return render(request, 'Order/MyOrders.html',{'pending_orders': pending_orders,'Processed_orders': Processed_orders,'delivered_orders': delivered_orders})


@login_required
def AcceptDelivery(request,code):
    order = Order.objects.get(id = code)
    order.delivery = request.user.rider
    order.save()
    return redirect('RiderDelivery')

@login_required
def delivered(request,code):
    order = Order.objects.get(id=code)
    order.status = "Delivered"
    order.save()
    return redirect('RiderDelivery')

@login_required
def RiderDelivery(request):
    if hasattr(request.user, 'rider'):
        rider = request.user.rider
        pending_deliveries = Order.objects.filter(status = 'Accepted', delivery = None)
        my_deliveries = Order.objects.filter(status='Delivered', delivery=rider)
        accepted_by_me = Order.objects.filter(status='Accepted', delivery=rider)
    return render(request, 'Order/RiderDelivery.html',{'accepted_by_me':accepted_by_me,'pending_deliveries':pending_deliveries,'my_deliveries':my_deliveries})


@login_required
def OrderRequests(request):
    orders = Order.objects.all()
    pending_count = Order.objects.filter(status ='Pending').count()
    accepted_count = Order.objects.filter(status = 'Accepted').count() + Order.objects.filter(status = 'Delivered').count()


    context = {
            'orders': orders,
            'pending_count':pending_count,
            'accepted_count':accepted_count,
            'total_orders': orders.count()
        }
    return render(request, 'Order/OrderRequest.html', context)
