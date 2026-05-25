from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render, get_object_or_404
from django.core.paginator import Paginator
from .models import Product, Category

# Create your views here.
def product_list(request):
    """Display all products with pagination"""
    products_list = Product.objects.all().order_by('-created_at')
    paginator = Paginator(products_list, 12)  # 12 products per page
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    return render(request, 'products/product_list.html', {'products': products})
def product_detail(request, product_id):
    """Display detailed information about a product"""
    product = get_object_or_404(Product, id=product_id)
    related_products = Product.objects.filter(category=product.category).exclude(id=product_id)[:4]
    return render(request, 'products/product_detail.html', {'product': product, 'related_products': related_products})

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'products/category_list.html', {'categories': categories})

def category_detail(request, category_id):
    """Display products filtered by category with pagination"""
    category = get_object_or_404(Category, id=category_id)
    products_list = Product.objects.filter(category=category).order_by('-created_at')
    paginator = Paginator(products_list, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    return render(request, 'products/category_detail.html', {'category': category, 'products': products})


@login_required # Cette ligne force l'utilisateur à être connecté pour voir son panier
def cart(request):
    cart = request.session.get("cart", {})
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = []
    total = Decimal("0.00")

    for product in products:
        quantity = cart.get(str(product.id), 0)
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal,
        })

    return render(request, "products/cart.html", {
        "cart_items": cart_items,
        "total": total,
    })


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        cart = request.session.get("cart", {})
        product_id_key = str(product.id)
        cart[product_id_key] = cart.get(product_id_key, 0) + 1
        request.session["cart"] = cart
        request.session.modified = True
        messages.success(request, f"{product.name} a été ajouté au panier.")
        return redirect("cart")

    return redirect("product_detail", product_id=product.id)


@login_required
def remove_from_cart(request, product_id):
    """Remove a product from the cart"""
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        cart = request.session.get("cart", {})
        product_id_key = str(product.id)
        if product_id_key in cart:
            del cart[product_id_key]
            request.session["cart"] = cart
            request.session.modified = True
            messages.success(request, f"{product.name} a été retiré du panier.")
        else:
            messages.warning(request, f"{product.name} n'était pas dans votre panier.")

    return redirect("cart")


@login_required
def clear_cart(request):
    """Clear the entire cart"""
    if request.method == "POST":
        request.session["cart"] = {}
        request.session.modified = True
        messages.success(request, "Votre panier a été vidé.")
    return redirect("cart")


@login_required
def update_cart_quantity(request, product_id):
    """Update product quantity in cart"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == "POST":
        quantity = request.POST.get('quantity', 1)
        try:
            quantity = int(quantity)
            if quantity < 1:
                quantity = 1
            elif quantity > product.stock:
                quantity = product.stock
                messages.warning(request, f"Quantité limitée au stock disponible: {product.stock}")
            
            cart = request.session.get("cart", {})
            if quantity == 0:
                cart.pop(str(product.id), None)
                messages.success(request, f"{product.name} a été retiré du panier.")
            else:
                cart[str(product.id)] = quantity
                messages.success(request, f"Quantité mise à jour pour {product.name}.")
            
            request.session["cart"] = cart
            request.session.modified = True
        except ValueError:
            messages.error(request, "Quantité invalide.")
    
    return redirect("cart")

