from django.shortcuts import render, redirect
from .models import Cart, Order

# Create your views here.
def AddCart(request):
    if request.method == 'POST':
        code = request.POST.get('code').strip().lower()
        food = Cart.objects.filter(code = code)
    return render(request, "")