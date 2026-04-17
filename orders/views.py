from django.shortcuts import render, redirect
from .models import Order, OrderItem
from cart.models import Cart, CartItem
from django.contrib import messages

def success(request):
    return render(request, 'orders/success.html')
def order_history(request):
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'orders/history.html', {
        'orders': orders
    })
def order_detail(request, order_id):
    order = Order.objects.get(id=order_id)
    items = OrderItem.objects.filter(order=order)

    return render(request, 'orders/detail.html', {
        'order': order,
        'items': items
    })

def checkout(request):

    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    cart = Cart.objects.get(user=request.user)
    items = CartItem.objects.filter(cart=cart)

    if not items.exists():
        messages.error(request, "Giỏ hàng đang trống!")
        return redirect('/cart/')

    total = sum(i.product.price * i.quantity for i in items)

    if request.method == 'POST':

        payment_method = request.POST.get('payment_method')

        order = Order.objects.create(
            user=request.user,
            full_name=request.POST['full_name'],
            address=request.POST['address'],
            phone=request.POST['phone'],
            total_price=total,
            payment_method=payment_method
        )

        for i in items:
            OrderItem.objects.create(
                order=order,
                product_name=i.product.name,
                price=i.product.price,
                quantity=i.quantity
            )

        items.delete()

        # ⭐ LOGIC ĐÚNG Ở ĐÂY
        if payment_method == 'cod':
            messages.success(request, "Đặt hàng COD thành công 🎉")
            return redirect('order_history')
        else:
            return redirect('qr_payment', order_id=order.id)

    return render(request, 'orders/checkout.html', {
        'items': items,
        'total': total
    })
def rebuy(request, order_id):
    order = Order.objects.get(id=order_id)

    for item in order.items.all():
        CartItem.objects.create(
            user=request.user,
            product=item.product,
            quantity=item.quantity
        )

    return redirect('/cart/')
def orders_home(request):
    return redirect('order_history')
def qr_payment(request, order_id):
    order = Order.objects.get(id=order_id)

    return render(request, 'orders/qr.html', {
        'order': order,
        'account_name': 'HA VAN CANH',   # 👈 đổi tên bạn
        'account_number': '1029893931',   # 👈 số tài khoản
        'bank': 'VCB'                     # 👈 ngân hàng
    })