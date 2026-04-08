from .models import Cart, Customer

def cart_item_count(request):
    customer = Customer.objects.filter(email='test@example.com').first()

    if not customer:
        return {'cart_count': 0}

    cart = Cart.objects.filter(customer=customer).first()

    if not cart:
        return {'cart_count': 0}

    count = sum(item.quantity for item in cart.items.all())

    return {'cart_count': count}