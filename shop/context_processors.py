from .models import CartItem


def cart_context(request):
    """Context processor to add cart info to all templates"""
    cart_count = 0
    cart_total = 0
    cart_items = []

    if request.user.is_authenticated:
        cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    else:
        session_key = request.session.session_key
        if session_key:
            cart_items = CartItem.objects.filter(session_key=session_key).select_related('product')

    for item in cart_items:
        cart_count += item.quantity
        cart_total += item.total_price

    return {
        'cart_count': cart_count,
        'cart_total': cart_total,
    }
