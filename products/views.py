from django.shortcuts import render, get_object_or_404
from .models import Product, Wishlist,Category, Banner
from django.db.models import Q
from django.http import JsonResponse
def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    banners = Banner.objects.filter(is_active=True)

    category_id = request.GET.get('category')
    brand = request.GET.get('brand')
    color = request.GET.get('color')
    q = request.GET.get('q')

    if category_id:
        products = products.filter(category_id=category_id)

    if brand:
        products = products.filter(brand__icontains=brand)

    if color:
        products = products.filter(color__icontains=color)

    if q:
        products = products.filter(name__icontains=q)

    return render(request, 'products/list.html', {
        'products': products,
        'categories': categories,
        'banners': banners,
    })
def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)

    related = Product.objects.filter(category=product.category).exclude(id=product.id)

    return render(request, 'products/detail.html', {
        'product': product,
        'related': related,
        'images': product.images.all()
    })
def add_wishlist(request, product_id):
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    product = Product.objects.get(id=product_id)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect('/')
def product_by_category(request, name):
    products = Product.objects.filter(category__name__iexact=name)

    # filter
    brand = request.GET.get('brand')
    color = request.GET.get('color')

    if brand:
        products = products.filter(brand__iexact=brand)

    if color:
        products = products.filter(color__iexact=color)

    categories = Category.objects.all()

    return render(request, 'products/category.html', {
        'products': products,
        'categories': categories,
        'current_category': name
    })
def search(request):
    query = request.GET.get('q')

    products = Product.objects.all()

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(brand__icontains=query) |
            Q(description__icontains=query) |
            Q(color__icontains=query)
        )

    return render(request, 'products/search.html', {
        'products': products,
        'query': query
    })
def update_cart(request, item_id):
    item = CartItem.objects.get(id=item_id)
    action = request.GET.get('action')

    if action == 'inc':
        item.quantity += 1

    elif action == 'dec':
        item.quantity -= 1

        # 🔥 nếu <= 0 → xóa luôn
        if item.quantity <= 0:
            item.delete()
            return JsonResponse({'deleted': True})

    item.save()

    return JsonResponse({
        'success': True,
        'quantity': item.quantity
    })