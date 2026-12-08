from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .models import Customer, Rider, Manager
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
# Create your views here.

                        ## Customer Functions

def CustomerRegister(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email').strip().lower()
        phone = request.POST.get('phone').strip()
        district = request.POST.get('district')
        area = request.POST.get('area')
        address = request.POST.get('address')
        photo = request.FILES.get('photo')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password and not confirm_password:
            return render(request, 'Customer_register.html', {'error':'Password was Empty!'})
        
        if password != confirm_password:
            return render(request, 'Customer_register.html', {'error':'Password did not match'})

        if not phone and not email and not name:
            return render(request, 'Customer_register.html', {'error':'Empty field!'})

        if Customer.objects.filter(phone = phone).exists():
            return render(request, 'Customer_register.html', {'error':'Phone number exists!'})

        if Customer.objects.filter(email = email).exists():
            return render(request, 'Customer_register.html', {'error':'Email exists!'})

        if name and phone and email:
            Customer.objects.create_user(
                name = name,
                email = email,
                phone = phone,
                district = district,
                area = area,
                address = address,
                photo = photo,
                password = password
            )
            return render(request, 'Customer_login.html', {'messege':'Customer Account Created Successfully.'})
        
    return render(request, 'Customer_register.html')


def CustomerLogin(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(
            request,
            email = email,
            password = password
        )
        if hasattr(user, 'Customer'):
            user = user.Customer
            if user is not None:
                login(request, user)
                return redirect('HOME')
            return render(request, 'Customer_login.html', {'error':'Customer account not Found!'})
        else:
            return render(request, 'Customer_login.html', {'error':'Customer account not Found!'})

    return render(request, 'Customer_login.html')


                                         ## Rider Functions

def RiderRegister(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email').strip().lower()
        phone = request.POST.get('phone').strip()
        address = request.POST.get('address')
        photo = request.FILES.get('photo')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password and not confirm_password:
            return render(request, 'Rider_register.html', {'error':'Password was Empty!'})
        
        if password != confirm_password:
            return render(request, 'Rider_register.html', {'error':'Password did not match'})

        if not phone and not email and not name:
            return render(request, 'Rider_register.html', {'error':'Empty field!'})

        if Rider.objects.filter(phone = phone).exists():
            return render(request, 'Rider_register.html', {'error':'Phone number exists!'})

        if Rider.objects.filter(email = email).exists():
            return render(request, 'Rider_register.html', {'error':'Email exists!'})

        if name and phone and email:
            Rider.objects.create_user(
                name = name,
                email = email,
                phone = phone,
                address = address,
                photo = photo,
                password = password
            )
            return render(request, 'Rider_login.html', {'messege':'Rider Account Created Successfully.'})
        
    return render(request, 'Rider_register.html')


def RiderLogin(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(
            request,
            email = email,
            password = password
        )
        if hasattr(user, 'Rider'):
            user = user.Rider
            if user is not None:
                login(request, user)
                return redirect('Home')
            return render(request, 'Rider_login.html', {'error':'Rider account not Found!'})
        else:
            return render(request, 'Rider_login.html', {'error':'Rider account not Found!'})

    return render(request, 'Rider_login.html')

                            ##Manager Function

def ManagerRegister(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email').strip().lower()
        phone = request.POST.get('phone').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password and not confirm_password:
            return render(request, '', {'error':'Password was Empty!'})
        
        if password != confirm_password:
            return render(request, '', {'error':'Password did not match'})

        if not phone and not email and not name:
            return render(request, '', {'error':'Empty field!'})

        if Manager.objects.filter(phone = phone).exists():
            return render(request, 'Rider_register.html', {'error':'Phone number exists!'})

        if Manager.objects.filter(email = email).exists():
            return render(request, 'Rider_register.html', {'error':'Email exists!'})

        if name and phone and email:
            Manager.objects.create_superuser(
                name = name,
                email = email,
                phone = phone,
                password = password
            )
            return render(request, '', {'messege':'Manager Account Created Successfully.'})
        
    return render(request, '')


def ManagerLogin(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(
            request,
            email = email,
            password = password
        )
        if hasattr(user, 'Manager'):
            user = user.Manager
            if user is not None:
                login(request, user)
                return redirect('Home')
            return render(request, 'Rider_login.html', {'error':'Manager account not Found!'})
        else:
            return render(request, 'Rider_login.html', {'error':'Manager account not Found!'})

    return render(request,'')



                                    ## For Manager, Rider and Customer

@login_required
def CommonLogout(request):
    logout(request)
    return redirect('Home')