from django.shortcuts import redirect, render
from .models import Cart, CartItem
from products.models import Product
from django.http import JsonResponse

def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect('/')

def cart_detail(request):
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)

    total = sum(item.product.price * item.quantity for item in items)

    return render(request, 'cart/cart.html', {
        'items': items,
        'total': total
    })
def increase_quantity(request, item_id):
    item = CartItem.objects.get(id=item_id)
    item.quantity += 1
    item.save()
    return redirect('/cart/')

def decrease_quantity(request, item_id):
    item = CartItem.objects.get(id=item_id)
    item.quantity -= 1

    if item.quantity <= 0:
        item.delete()
    else:
        item.save()

    return redirect('/cart/')


def remove_item(request, item_id):
    item = CartItem.objects.get(id=item_id)
    item.delete()
    return redirect('/cart/')
def add_to_cart_ajax(request, product_id):

    if not request.user.is_authenticated:
        return JsonResponse({'login': True})

    product = Product.objects.get(id=product_id)

    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        item.quantity += 1
        item.save()

    return JsonResponse({
        'success': True,
        'product': product.name
    })

def update_cart(request, item_id):

    action = request.GET.get('action')

    item = CartItem.objects.get(id=item_id)

    if action == 'inc':
        item.quantity += 1

    elif action == 'dec':
        item.quantity -= 1
        if item.quantity <= 0:
            item.delete()
            return JsonResponse({'deleted': True})

    item.save()

    return JsonResponse({
        'success': True,
        'quantity': item.quantity,
        'total': item.cart.total_price() if hasattr(item.cart, 'total_price') else 0
    })