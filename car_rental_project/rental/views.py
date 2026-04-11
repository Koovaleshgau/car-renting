from django.shortcuts import render, redirect
from urllib.parse import quote_plus
from .models import Car, Customer, Booking, Payment, Review
from .forms import BookingForm, CustomerForm, PaymentForm, ReviewForm


def get_car_image_url(car):
    if car.image:
        return car.image.url
    query = quote_plus(f"{car.brand} {car.model} car")
    return f"https://source.unsplash.com/featured/480x320?{query}"


def home(request):
    available_cars = list(Car.objects.filter(availability_status=True)[:12])
    for car in available_cars:
        car.image_url = get_car_image_url(car)
    return render(request, 'home.html', {'slider_cars': available_cars})


def register(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save(commit=False)
            customer.password = form.cleaned_data['password']  # In real app, hash password
            customer.save()
            return redirect('login')
    else:
        form = CustomerForm()
    return render(request, 'register.html', {'form': form})


def login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        try:
            customer = Customer.objects.get(email=email, password=password)
            request.session['customer_id'] = customer.id
            return redirect('home')
        except Customer.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')


def cars(request):
    all_cars = list(Car.objects.all())
    for car in all_cars:
        car.image_url = get_car_image_url(car)
    return render(request, 'cars.html', {'cars': all_cars})


def booking(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    customer = Customer.objects.get(id=customer_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = customer
            booking.save()
            request.session['previous_page'] = request.META.get('HTTP_REFERER')
            return redirect('payment', booking_id=booking.id)
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})


def payment(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    rental_days = (booking.end_date - booking.start_date).days
    rental_days = rental_days if rental_days > 0 else 1
    total_due = booking.car.price_per_day * rental_days

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.booking = booking
            payment.save()
            booking.car.availability_status = False
            booking.car.save()
            return redirect('home')
    else:
        form = PaymentForm(initial={'booking': booking, 'amount': total_due})

    return render(
        request,
        'payment.html',
        {
            'form': form,
            'booking': booking,
            'rental_days': rental_days,
            'total_due': total_due,
        },
    )


def history(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    customer = Customer.objects.get(id=customer_id)
    if request.method == 'POST':
        booking_id = request.POST.get('delete_booking_id')
        if booking_id:
            try:
                booking = Booking.objects.get(id=booking_id, customer=customer)
                booking.delete()
                request.session.flush()
                return redirect('home')
            except Booking.DoesNotExist:
                pass
    bookings = Booking.objects.filter(customer=customer)
    return render(request, 'history.html', {'bookings': bookings})


def review(request, car_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    customer = Customer.objects.get(id=customer_id)
    car = Car.objects.get(id=car_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.customer = customer
            review.car = car
            review.save()
            return redirect('cars')
    else:
        form = ReviewForm()
    return render(request, 'review.html', {'form': form, 'car': car})


def logout(request):
    request.session.flush()
    return redirect('home')
