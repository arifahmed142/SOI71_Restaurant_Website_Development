from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .models import Customer, Rider, Manager, Profile
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

                        ## Customer Functions

def CustomerRegister(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email','').strip().lower()
        phone = request.POST.get('phone','').strip()
        district = request.POST.get('district')
        area = request.POST.get('area')
        address = request.POST.get('address')
        photo = request.FILES.get('photo')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password or not confirm_password:
            return render(request, 'Customer/register.html', {'error':'Password was Empty!'})
        
        if password != confirm_password:
            return render(request, 'Customer/register.html', {'error':'Password did not match'})

        if not phone or not email or not name:
            return render(request, 'Customer/register.html', {'error':'Empty field!'})

        if Profile.objects.filter(phone = phone).exists():
            return render(request, 'Customer/register.html', {'error':'Phone number exists!'})

        if Profile.objects.filter(email = email).exists():
            return render(request, 'Customer/register.html', {'error':'Email exists!'})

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
            messages.success(request,'Customer Account Created Successfully.')
            return redirect('Customer_login')
        
    return render(request, 'Customer/register.html')


def CustomerLogin(request):
    if request.method == "POST":
        email = request.POST.get('email','').strip().lower()
        password = request.POST.get('password')
        user = authenticate(
            request,
            email = email,
            password = password
        )
        if user is not None:
            login(request, user)
            return redirect('Home')
        return render(request, 'Customer/login.html', {'error':'Customer account not Found!'})
    
    return render(request, 'Customer/login.html')


                                         ## Rider Functions

def RiderRegister(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email','').strip().lower()
        phone = request.POST.get('phone','').strip()
        address = request.POST.get('address')
        photo = request.FILES.get('photo')
        working_area = request.POST.get('working_area')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password or not confirm_password:
            return render(request, 'Rider/register.html', {'error':'Password was Empty!'})
        
        if password != confirm_password:
            return render(request, 'Rider/register.html', {'error':'Password did not match'})

        if not phone or not email or not name:
            return render(request, 'Rider/register.html', {'error':'Empty field!'})

        if Profile.objects.filter(phone = phone).exists():
            return render(request, 'Rider/register.html', {'error':'Phone number exists!'})

        if Profile.objects.filter(email = email).exists():
            return render(request, 'Rider/register.html', {'error':'Email exists!'})

        if name and phone and email:
            Rider.objects.create_user(
                name = name,
                email = email,
                phone = phone,
                address = address,
                photo = photo,
                password = password,
                working_area = working_area
            )
            messages.success(request,'Rider Account Created Successfully.')
            return redirect('Rider_login')
        
    return render(request, 'Rider/register.html')


def RiderLogin(request):
    if request.method == "POST":
        email = request.POST.get('email','').strip().lower()
        password = request.POST.get('password')
        user = authenticate(
            request,
            email = email,
            password = password
        )
        if user is not None:
            login(request, user)
            return redirect('RiderProfile')
        return render(request, 'Rider/login.html', {'error':'Rider account not Found!'})
    return render(request, 'Rider/login.html')

                            ##Manager Function

def ManagerRegister(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email','').strip().lower()
        phone = request.POST.get('phone','').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password or not confirm_password:
            return render(request, 'Manager/register.html', {'error':'Password was Empty!'})
        
        if password != confirm_password:
            return render(request, 'Manager/register.html', {'error':'Password did not match'})

        if not phone or not email or not name:
            return render(request, 'Manager/register.html', {'error':'Empty field!'})

        if Profile.objects.filter(phone = phone).exists():
            return render(request, 'Manager/register.html', {'error':'Phone number exists!'})

        if Profile.objects.filter(email = email).exists():
            return render(request, 'Manager/register.html', {'error':'Email exists!'})

        if name and phone and email:
            Manager.objects.create_superuser(
                name = name,
                email = email,
                phone = phone,
                password = password
            )
            messages.success(request,'Manager Account Created Successfully.')
            return redirect('Manager_login')
        
    return render(request, 'Manager/register.html')


def ManagerLogin(request):
    if request.method == "POST":
        email = request.POST.get('email','').strip().lower()
        password = request.POST.get('password')
        user = authenticate(
            request,
            email = email,
            password = password
        )
        if user is not None:
            if user.is_superuser:
                login(request, user)
                return redirect('Home')
        return render(request, 'Manager/login.html', {'error':'Manager account not Found!!'})
        
    return render(request,'Manager/login.html')



                                    ## For Manager, Rider and Customer

@login_required
def CommonLogout(request):
    logout(request)
    return redirect('Home')

                                        ##Profiles

@login_required
def CustomerProfile(request):
    customer = request.user.customer
    return render(request, 'Customer/profile.html', {
        'customer': customer
    })


@login_required
def RiderProfile(request):
    rider = request.user.rider
    return render(request, 'Rider/profile.html', {
        'rider': rider
    })


@login_required
def ManagerProfile(request):
    manager = request.user.manager
    return render(request, 'Manager/profile.html', {
        'manager': manager
    })

@login_required
def EditProfile(request):

    # Identify the logged-in user's profile type
    try:
        profile = Customer.objects.get(email=request.user.email)
        user_type = 'Customer'

    except Customer.DoesNotExist:
        try:
            profile = Rider.objects.get(email=request.user.email)
            user_type = 'Rider'

        except Rider.DoesNotExist:
            try:
                profile = Manager.objects.get(email=request.user.email)
                user_type = 'Manager'

            except Manager.DoesNotExist:
                messages.error(request, 'Profile not found!')
                return redirect('Home')

    if request.method == "POST":

        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()

        if not name or not phone:
            return render(request, 'EditProfile.html', {
                'profile': profile,
                'user_type': user_type,
                'error': 'Name and phone are required!'
            })

        # Check whether another user already uses this phone number
        if Profile.objects.filter(phone=phone).exclude(email=request.user.email).exists():
            return render(request, 'EditProfile.html', {
                'profile': profile,
                'user_type': user_type,
                'error': 'This phone number is already registered!'
            })

        profile.name = name
        profile.phone = phone

        if user_type == 'Customer':
            profile.district = request.POST.get('district', '').strip()
            profile.area = request.POST.get('area', '').strip()
            profile.address = request.POST.get('address', '').strip()

        elif user_type == 'Rider':
            profile.address = request.POST.get('address', '').strip()
            profile.working_area = request.POST.get('working_area')

        # Update profile photo if a new one was uploaded
        if user_type in ['Customer', 'Rider']:
            photo = request.FILES.get('photo')

            if photo:
                profile.photo = photo

        profile.save()

        messages.success(request, 'Profile updated successfully!')
        if hasattr(request.user, 'customer'):
            return redirect('CustomerProfile')
        elif hasattr(request.user, 'manager'):
            return redirect('ManagerProfile')
        else:
            return redirect('RiderProfile')

    return render(request, 'EditProfile.html', {
        'profile': profile,
        'user_type': user_type
    })