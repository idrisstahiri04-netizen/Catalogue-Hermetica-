from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import connection
from django.db.models import Count, Q
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .embeddings import cosine_similarity, embed_text
from .models import Category, Product


def _active_categories():
    return Category.objects.annotate(
        product_total=Count('products', filter=Q(products__is_active=True), distinct=True)
    ).filter(product_total__gt=0)


def product_list(request):
    """Display active products with pagination."""
    products_list = Product.objects.filter(is_active=True).select_related('category')
    paginator = Paginator(products_list, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    categories = _active_categories().order_by('name')
    featured_products = Product.objects.filter(is_active=True).select_related('category')[:3]
    context = {
        'products': products,
        'featured_categories': categories[:4],
        'featured_products': featured_products,
        'catalog_total': products_list.count(),
        'category_total': categories.count(),
    }
    return render(request, 'products/product_list.html', context)


def _semantic_search(query_vector, limit=12):
    """Renvoie les ouvrages les plus proches du vecteur de la requête.

    Sur PostgreSQL on délègue le calcul à pgvector (indexé, côté base). Sur les
    autres backends (ex. SQLite en local) pgvector n'existe pas : on récupère les
    vecteurs et on calcule la similarité cosinus en Python. Le catalogue étant
    modeste, ce parcours en mémoire reste instantané.
    """
    candidates = (
        Product.objects.filter(is_active=True, description_embedding__isnull=False)
        .select_related('category')
    )

    if connection.vendor == 'postgresql':
        from pgvector.django import CosineDistance

        return list(
            candidates
            .annotate(distance=CosineDistance('description_embedding', query_vector))
            .order_by('distance')[:limit]
        )

    scored = []
    for product in candidates:
        embedding = product.description_embedding
        if embedding is None:
            continue
        scored.append((cosine_similarity(query_vector, embedding), product))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [product for _, product in scored[:limit]]


def oracle_search(request):
    """Oracle Sémantique : recherche d'ouvrages par le sens de la requête.

    On vectorise l'intention de l'utilisateur puis on retrouve les ouvrages dont
    le vecteur est le plus proche (similarité cosinus). Fonctionne sur PostgreSQL
    (pgvector) comme sur SQLite (fallback Python), donc testable en local sans
    Docker.
    """
    query = (request.GET.get('q') or '').strip()
    results = []
    error = None

    if query:
        try:
            query_vector = embed_text(query)
        except Exception:
            query_vector = None
            error = "L'Oracle est momentanément indisponible. Réessayez plus tard."

        if query_vector is not None:
            results = _semantic_search(query_vector)

    return render(request, 'products/oracle_search.html', {
        'query': query,
        'results': results,
        'error': error,
    })


def product_detail(request, product_id):
    """Display detailed information about a product."""
    product = get_object_or_404(
        Product.objects.select_related('category'),
        id=product_id,
        is_active=True,
    )
    related_products = (
        Product.objects.filter(category=product.category, is_active=True)
        .exclude(id=product_id)
        .select_related('category')[:4]
    )
    return render(request, 'products/product_detail.html', {'product': product, 'related_products': related_products})


def category_list(request):
    categories = _active_categories().order_by('name')
    return render(request, 'products/category_list.html', {'categories': categories})


def category_detail(request, category_id):
    """Display active products filtered by category with pagination."""
    category = get_object_or_404(Category, id=category_id)
    products_list = Product.objects.filter(category=category, is_active=True).select_related('category')
    paginator = Paginator(products_list, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    related_categories = _active_categories().exclude(id=category.id).order_by('name')[:3]
    return render(
        request,
        'products/category_detail.html',
        {'category': category, 'products': products, 'related_categories': related_categories},
    )


@login_required
def cart(request):
    cart = request.session.get("cart", {})
    products = Product.objects.filter(id__in=cart.keys(), is_active=True)
    cart_items = []
    total = Decimal("0.00")

    for product in products:
        quantity = cart.get(str(product.id), 0)
        if quantity < 1:
            continue
        quantity = min(quantity, product.stock)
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
    product = get_object_or_404(Product, id=product_id, is_active=True)

    if request.method == "POST":
        if product.stock < 1:
            messages.warning(request, f"{product.name} n'est pas disponible.")
            return redirect("product_detail", product_id=product.id)

        cart = request.session.get("cart", {})
        product_id_key = str(product.id)
        cart[product_id_key] = min(cart.get(product_id_key, 0) + 1, product.stock)
        request.session["cart"] = cart
        request.session.modified = True
        messages.success(request, f"{product.name} a été ajouté au panier.")
        return redirect("cart")

    return redirect("product_detail", product_id=product.id)


@login_required
def remove_from_cart(request, product_id):
    """Remove a product from the cart."""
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
    """Clear the entire cart."""
    if request.method == "POST":
        request.session["cart"] = {}
        request.session.modified = True
        messages.success(request, "Votre panier a été vidé.")
    return redirect("cart")


@login_required
def update_cart_quantity(request, product_id):
    """Update product quantity in cart."""
    product = get_object_or_404(Product, id=product_id, is_active=True)

    if request.method == "POST":
        quantity = request.POST.get('quantity', 1)
        try:
            quantity = int(quantity)
            if quantity > product.stock:
                quantity = product.stock
                messages.warning(request, f"Quantité limitée au stock disponible: {product.stock}")

            cart = request.session.get("cart", {})
            if quantity < 1:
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
