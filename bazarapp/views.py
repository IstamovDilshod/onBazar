# from django.shortcuts import render, get_object_or_404, redirect
# from django.views import View
# from .models import Product, Category, Order, Customer ,SubCategory, AddToCartView, Cart, CartItem

# class BaseView(View):
#     def get(self, request, *args, **kwargs):
#         products = Product.objects.all()
#         categories = Category.objects.all()
#         return render(request, 'base.html', 
#         {'products': products, 'categories': categories})


# class ProductDetailView(View):
#     def get(self, request, slug, *args,**kwargs):
#         product = Product.objects.get(slug=slug)
#         categories = Category.objects.all()
#         return render(request, 'product_detail.html', 
#         {'product': product ,  'categories': categories})


# class CategoryDetailView(View):
#     def get(self, request, slug, *args, **kwargs):
#         category = Category.objects.get(slug=slug)
#         products = Product.objects.filter(category=category)
#         subcategories = SubCategory.objects.filter(category=category)
#         return render(request, 'category_detail.html',
#         {'category': category, 'products': products, 'subcategories': subcategories})
    

# class SubCategoryDetailView(View):
#     def get(self, request, slug, *args, **kwargs):
#         subcategory = SubCategory.objects.get(slug=slug)
#         products = Product.objects.filter(category=subcategory.category)
#         return render(request, 'subcategory_detail.html',
#         {'subcategory': subcategory, 'products': products})




# class AddToCartView(View):
#     def post(self, request, slug):
#         product = get_object_or_404(Product, slug=slug)

#         customer, created = Customer.objects.get_or_create(
#             email='test@example.com',
#             defaults={
#                 'name': 'Test User',
#                 'address': 'Tashkent',
#                 'phone_number': '+998900000000'
#             }
#         )

#         cart, created = Cart.objects.get_or_create(customer=customer)

#         cart_item, item_created = CartItem.objects.get_or_create(
#             cart=cart,
#             product=product,
#             defaults={'quantity': 1}
#         )

#         if not item_created:
#             cart_item.quantity += 1

#         cart_item.total_price = cart_item.product.price * cart_item.quantity
#         cart_item.save()

#         return redirect('base')

# # Create your views here.



from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Product, Category, Order, Customer, SubCategory, Cart, CartItem


class BaseView(View):
    def get(self, request, *args, **kwargs):
        products = Product.objects.all()
        categories = Category.objects.all()
        return render(request, 'base.html', {
            'products': products,
            'categories': categories
        })


class ProductDetailView(View):
    def get(self, request, slug, *args, **kwargs):
        product = get_object_or_404(Product, slug=slug)
        categories = Category.objects.all()
        return render(request, 'product_detail.html', {
            'product': product,
            'categories': categories
        })


class CategoryDetailView(View):
    def get(self, request, slug, *args, **kwargs):
        category = get_object_or_404(Category, slug=slug)
        products = Product.objects.filter(category=category)
        subcategories = SubCategory.objects.filter(category=category)

        return render(request, 'category_detail.html', {
            'category': category,
            'products': products,
            'subcategories': subcategories
        })


class SubCategoryDetailView(View):
    def get(self, request, slug, *args, **kwargs):
        subcategory = get_object_or_404(SubCategory, slug=slug)
        products = Product.objects.filter(subcategory=subcategory)

        return render(request, 'subcategory_detail.html', {
            'subcategory': subcategory,
            'products': products
        })


class AddToCartView(View):
    def post(self, request, slug):
        product = get_object_or_404(Product, slug=slug)

        customer, created = Customer.objects.get_or_create(
            email='test@example.com',
            defaults={
                'name': 'Test User',
                'address': 'Tashkent',
                'phone_number': '+998900000000'
            }
        )

        cart, created = Cart.objects.get_or_create(customer=customer)

        cart_item, item_created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': 1}
        )

        if not item_created:
            cart_item.quantity += 1

        cart_item.save()
        return redirect('cart')


class CartView(View):
    def get(self, request):
        customer = Customer.objects.filter(email='test@example.com').first()

        if not customer:
            return render(request, 'cart.html', {
                'cart': None,
                'items': [],
                'total_price': 0
            })

        cart, created = Cart.objects.get_or_create(customer=customer)
        items = cart.items.all()
        total_price = cart.get_total_price()

        return render(request, 'cart.html', {
            'cart': cart,
            'items': items,
            'total_price': total_price
        })


class RemoveFromCartView(View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)
        item.delete()
        return redirect('cart')


class IncreaseQuantityView(View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)
        item.quantity += 1
        item.save()
        return redirect('cart')


class DecreaseQuantityView(View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)

        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()

        return redirect('cart')
    

class CreateOrderView(View):
    def post(self, request, *args, **kwargs):
        customer = Customer.objects.get(email='test@example.com')
        cart = Cart.objects.get(customer=customer)

        cart_items = cart.items.all()
        buying_type = request.POST.get('buying_type', 'self')

        for item in cart_items:
            Order.objects.create(
                product=item.product,
                quantity=item.quantity,
                total_price=item.total_price,
                buying_type=buying_type
            )

        cart_items.delete()

        return redirect('cart')