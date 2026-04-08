from django import views
from django.urls import path
from .views import BaseView, ProductDetailView, CategoryDetailView, SubCategoryDetailView, AddToCartView, CartView,RemoveFromCartView,IncreaseQuantityView, DecreaseQuantityView, CreateOrderView

urlpatterns = [
    path('', BaseView.as_view(), name='base'),
    path('product/<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),
    path('category/<slug:slug>/', CategoryDetailView.as_view(), name='category-detail'),
    path('subcategory/<slug:slug>/', SubCategoryDetailView.as_view(), name='subcategory-detail'),
    path('add-to-cart/<slug:slug>/', AddToCartView.as_view(), name='add_to_cart'),
 path('cart/', CartView.as_view(), name='cart'),
    path('remove-from-cart/<int:item_id>/', RemoveFromCartView.as_view(), name='remove_from_cart'),
    path('increase-quantity/<int:item_id>/', IncreaseQuantityView.as_view(), name='increase_quantity'),
    path('decrease-quantity/<int:item_id>/', DecreaseQuantityView.as_view(), name='decrease_quantity'),
    path('create-order/', CreateOrderView.as_view(), name='create_order'),
    # path('create-order/', views.CreateOrderView.as_view(), name='create-order'),
]


