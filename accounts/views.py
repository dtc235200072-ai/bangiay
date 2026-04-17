from django.contrib.auth.models import User
from django.contrib.auth import login
from django.shortcuts import render, redirect
from orders.models import Order
from django.contrib.auth.decorators import login_required
def register(request):
    if request.method == 'POST':
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        login(request, user)
        return redirect('/')

    return render(request, 'accounts/register.html')
@login_required
@login_required
def dashboard(request):
    profile = request.user.profile
    orders = Order.objects.filter(user=request.user).order_by('-id')

    return render(request, 'accounts/dashboard.html', {
        'orders': orders,
        'profile': profile
    })
def my_orders(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'accounts/my_orders.html', {
        'orders': orders
    })
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from orders.models import Order   # nếu bạn có app orders

@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')

@login_required
def profile(request):
    user = request.user

    if request.method == 'POST':
        user.first_name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.save()

    return render(request, 'accounts/profile.html', {'user': user})

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-id')
    return render(request, 'accounts/orders.html', {'orders': orders})
@login_required
def update_profile(request):
    profile = request.user.profile

    if request.method == "POST":
        request.user.username = request.POST.get('username')
        request.user.email = request.POST.get('email')
        profile.phone = request.POST.get('phone')

        if request.FILES.get('avatar'):
            profile.avatar = request.FILES['avatar']

        request.user.save()
        profile.save()

        return redirect('/accounts/dashboard/')

    return redirect('/accounts/dashboard/')
from django.contrib.auth import update_session_auth_hash

@login_required
def change_password(request):
    if request.method == "POST":
        new_pass = request.POST.get('password')
        request.user.set_password(new_pass)
        request.user.save()
        update_session_auth_hash(request, request.user)
        return redirect('/accounts/dashboard/')