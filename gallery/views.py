
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.db import transaction
from django.utils.dateparse import parse_date
from decimal import Decimal, InvalidOperation

from .models import (
    HomePage,
    Service,
    Myzivara,
    MehandiDesign,
    BookingService,
    BeauticianImage,
    BeauticianOrder,
    MehandiOrder,
    MehandiOrderItem,
    ArtistApplication,
)

from .forms import (
    SignupForm,
    LoginForm,
    BeauticianBookingForm,
    ArtistApplicationForm,
)


# ==============================
# HOME PAGE
# ==============================

def home(request):

    homepage = HomePage.objects.first()
    services = Service.objects.all()

    return render(request, 'base.html', {
        'homepage': homepage,
        'services': services
    })


# ==============================
# GALLERY PAGE
# ==============================

def gallery(request):

    chocolates = Myzivara.objects.all()

    return render(request, 'gallery.html', {
        'chocolates': chocolates
    })


# ==============================
# CONTACT PAGE
# ==============================

def contact(request):

    return render(request, 'contact.html')


# ==============================
# ABOUT PAGE
# ==============================

def about(request):

    return render(request, 'about.html')


# ==============================
# MEHANDI DESIGNS PAGE
# ==============================

def mehandidesigns(request):

    designs = MehandiDesign.objects.all()

    return render(request, 'mehandidesigns.html', {
        'designs': designs
    })


# ==============================
# BOOK YOUR APPOINTMENT
# ==============================

@login_required(login_url='login')
def book(request):

    services = BookingService.objects.all()

    return render(request, 'book.html', {
        'services': services
    })


# ==============================
# SIGNUP PAGE
# ==============================

def signup(request):

    if request.method == 'POST':

        form = SignupForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('book')

    else:

        form = SignupForm()

    return render(request, 'signup.html', {
        'form': form
    })


# ==============================
# LOGIN PAGE
# ==============================

def login_view(request):

    next_url = request.POST.get('next') or request.GET.get('next')

    # Convert string 'None' into actual None
    if next_url == 'None':
        next_url = None

    if request.method == 'POST':

        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:

                login(request, user)

                if next_url and url_has_allowed_host_and_scheme(
                    next_url,
                    allowed_hosts={request.get_host()}
                ):
                    return redirect(next_url)

                return redirect('book')

            else:
                messages.error(
                    request,
                    'Invalid username or password!'
                )

    else:
        form = LoginForm()

    return render(request, 'login.html', {
        'form': form,
        'next': next_url
    })


# ==============================
# LOGOUT
# ==============================

def logout_view(request):

    if request.method == 'POST':

        logout(request)

    return redirect('home')


# ==============================
# BEAUTICIAN PAGE
# ==============================

def beautician(request):

    images = BeauticianImage.objects.all()

    return render(request, 'beautician.html', {
        'images': images
    })


# ==============================
# MEHANDI BOOKING PAGE
# ==============================

@login_required(login_url='login')
def mehandibooking(request):

    designs = MehandiDesign.objects.all()

    if request.method == 'POST':

        selected_ids = request.POST.getlist('selected_designs')

        customer_name = request.POST.get(
            'customer_name', ''
        ).strip()

        phone = request.POST.get(
            'phone', ''
        ).strip()

        booking_date = request.POST.get('booking_date')

        # Check design selection
        if not selected_ids:

            messages.error(
                request,
                'Please select at least one design.'
            )

            return render(request, 'mehandibooking.html', {
                'designs': designs
            })

        # Check customer details
        if not customer_name or not phone or not booking_date:

            messages.error(
                request,
                'Please fill all customer details.'
            )

            return render(request, 'mehandibooking.html', {
                'designs': designs
            })

        # Validate selected designs
        selected_designs = MehandiDesign.objects.filter(
            id__in=selected_ids
        )

        if selected_designs.count() != len(set(selected_ids)):

            messages.error(
                request,
                'Invalid design selection.'
            )

            return render(request, 'mehandibooking.html', {
                'designs': designs
            })

        # Validate date
        event_date = parse_date(booking_date)

        if not event_date:

            messages.error(
                request,
                'Please select a valid booking date.'
            )

            return render(request, 'mehandibooking.html', {
                'designs': designs
            })

        order_items = []
        total = Decimal('0.00')

        # Calculate total amount
        try:

            for design in selected_designs:

                hands = int(
                    request.POST.get(
                        f'hands_{design.id}', 1
                    )
                )

                if hands < 1 or hands > 4:
                    raise ValueError

                price = Decimal(str(design.price))

                subtotal = price * hands

                total += subtotal

                order_items.append({
                    'design': design,
                    'hands': hands,
                    'price': price,
                    'subtotal': subtotal
                })

        except (ValueError, InvalidOperation):

            messages.error(
                request,
                'Invalid hands or price selection.'
            )

            return render(request, 'mehandibooking.html', {
                'designs': designs
            })

        # Save booking and selected designs
        try:

            with transaction.atomic():

                order = MehandiOrder.objects.create(

                    user=request.user,

                    customer_name=customer_name,

                    phone=phone,

                    booking_date=event_date,

                    total_amount=total,

                    payment_method='Cash on Delivery'
                )

                for item in order_items:

                    MehandiOrderItem.objects.create(

                        order=order,

                        design=item['design'],

                        number_of_hands=item['hands'],

                        price_per_hand=item['price'],

                        subtotal=item['subtotal']
                    )

            messages.success(
                request,
                'Your Mehandi booking was submitted successfully!'
            )

            return redirect(
                'mehandi_confirmation',
                order_id=order.id
            )

        except Exception:

            messages.error(
                request,
                'Booking could not be completed. Please try again.'
            )

    return render(request, 'mehandibooking.html', {
        'designs': designs
    })


# ==============================
# MEHANDI BOOKING CONFIRMATION
# ==============================

@login_required(login_url='login')
def mehandi_confirmation(request, order_id):

    order = get_object_or_404(
        MehandiOrder,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'mehandi_confirmation.html',
        {'order': order}
    )


# ==============================
# ARTIST APPLICATION
# ==============================

@login_required(login_url='login')
def apply(request):

    # One application per user
    existing_application = ArtistApplication.objects.filter(
        user=request.user
    ).first()

    if existing_application:

        messages.info(
            request,
            'You have already submitted your application.'
        )

        return redirect('my_application')

    if request.method == 'POST':

        form = ArtistApplicationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            application = form.save(commit=False)

            application.user = request.user

            application.save()

            messages.success(
                request,
                'Your application submitted successfully!'
            )

            return redirect('my_application')

        else:

            messages.error(
                request,
                'Please correct the errors and submit again.'
            )

    else:

        form = ArtistApplicationForm()

    return render(request, 'apply.html', {
        'form': form
    })


# ==============================
# MY APPLICATION
# ==============================

@login_required(login_url='login')
def my_application(request):

    application = ArtistApplication.objects.filter(
        user=request.user
    ).first()

    return render(request, 'my_application.html', {
        'application': application
    })


# ==============================
# BEAUTICIAN BOOKING
# ==============================

@login_required(login_url='login')
def beauticianbooking(request):

    if request.method == 'POST':

        form = BeauticianBookingForm(request.POST)

        if form.is_valid():

            booking = form.save(commit=False)

            booking.user = request.user

            booking.save()

            messages.success(
                request,
                'Your Beautician appointment booked successfully!'
            )

            return redirect(
                'beautician_confirmation',
                booking_id=booking.id
            )

        else:

            messages.error(
                request,
                'Please correct the errors and try again.'
            )

    else:

        form = BeauticianBookingForm()

    return render(request, 'beauticianbooking.html', {
        'form': form
    })


# ==============================
# BEAUTICIAN BOOKING CONFIRMATION
# ==============================

@login_required(login_url='login')
def beautician_confirmation(request, booking_id):

    booking = get_object_or_404(
        BeauticianOrder,
        id=booking_id,
        user=request.user
    )

    return render(request, 'beautician_confirmation.html', {
        'booking': booking
    })
