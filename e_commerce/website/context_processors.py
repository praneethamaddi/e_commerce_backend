# website/context_processors.py
def cart_count(request):
    """
    Adds 'cart_count' to template context (sum of quantities) as an integer.
    """
    try:
        cart = request.session.get('cart', {})
        # cart values may be strings, so coerce safely to int
        count = sum(int(q) for q in cart.values()) if cart else 0
    except Exception:
        count = 0
    return {'cart_count': int(count)}
