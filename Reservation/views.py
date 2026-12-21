from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from secrets import token_hex
from .models import reservation
from django.db.models import Case, When, Value, IntegerField

@login_required
def MyReservations(request):

    if not hasattr(request.user, 'customer'):
        messages.error(request, 'Only customers can book a table.')
        return redirect('Home')
    customer = request.user.customer

    if request.method == 'POST':
        try:
            seat = int(request.POST.get('seat'))
            duration = int(request.POST.get('duration'))
            date = datetime.strptime(request.POST.get('date'), '%Y-%m-%d').date()
            time = datetime.strptime(request.POST.get('time'), '%H:%M').time()

            if seat < 2 or seat > 12:
                raise ValueError('Number of guests must be between 2 and 12.')

            if duration < 1 or duration > 3:
                raise ValueError('Duration must be between 1 and 3 hours.')

            if date < timezone.localdate():
                raise ValueError('You cannot book a past date.')

            code = 'RSV' + token_hex(3).upper()

            while reservation.objects.filter(code=code).exists():
                code = 'RSV' + token_hex(3).upper()

            reservation.objects.create(
                code=code,
                customer=customer,
                seat=seat,
                date=date,
                time=time,
                duration=duration,
                status='Pending'
            )

            messages.success(
                request,
                f'Reservation {code} submitted successfully!'
            )

            return redirect('Reservation')

        except (ValueError, TypeError):
            messages.error(request, 'Please enter valid reservation details.')

    reservations = reservation.objects.filter(customer=customer).annotate(status_order=Case(
        When(status='Pending', then=Value(1)),
        When(status='Accepted', then=Value(2)),
        When(status='Rejected', then=Value(3)),
        default=Value(4),
        output_field=IntegerField()
    )).order_by('status_order', 'date', 'time')

    return render(request, 'CustomerReservation.html', {
        'reservations': reservations,
        'pending_count': reservations.filter(status='Pending').count(),
        'accepted_count': reservations.filter(status='Accepted').count(),
        'today': timezone.localdate(),
    })


@login_required
def ManagerReservations(request):

    if not hasattr(request.user, 'manager'):
        messages.error(request, 'Only managers can access this page.')
        return redirect('Home')

    reservations = reservation.objects.all().annotate(status_order=Case(
            When(status='Pending', then=Value(1)),
            When(status='Accepted', then=Value(2)),
            When(status='Rejected', then=Value(3)),
            default=Value(4),
            output_field=IntegerField()
        )).order_by('status_order', 'date', 'time')

    return render(request, 'ProcessReservation.html', {
        'reservations': reservations,
        'pending_count': reservations.filter(status='Pending').count(),
        'accepted_count': reservations.filter(status='Accepted').count(),
        'rejected_count': reservations.filter(status='Rejected').count(),
    })


@login_required
def AcceptReservation(request,code):
    reserve = reservation.objects.get(code=code)
    reserve.status = "Accepted"
    reserve.save()
    return redirect("ManagerReservations")


@login_required
def RejectReservation(request,code):
    reserve = reservation.objects.get(code=code)
    reserve.status = "Rejected"
    reserve.save()
    return redirect("ManagerReservations")