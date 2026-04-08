# from django.db import models
# from django.urls import reverse
# import os
# from PIL import Image

# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     slug = models.SlugField(unique=True)
#     description = models.TextField()
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     stock = models.IntegerField()
#     image = models.ImageField(upload_to='product_images/')
#     category = models.ForeignKey('Category', on_delete=models.CASCADE , related_name='categories')
#     subcategory = models.ForeignKey('SubCategory', on_delete=models.CASCADE, related_name='subcategories', null=True, blank=True)
#     image = models.ImageField(upload_to='product_images/', null=True, blank=True)
#     image1 = models.ImageField(upload_to='product_images/', null=True, blank=True)
#     image2 = models.ImageField(upload_to='product_images/', null=True, blank=True)
    
    
#     def get_absolute_url(self):
#         return reverse('product-detail', kwargs={'slug': self.slug})
        
#     def resize_image(self):
#         for img_field in [self.image, self.image1, self.image2]:
#             if img_field:
#                 img_path = img_field.path
#                 with Image.open(img_path) as img:
#                     img.thumbnail((800, 800))
#                     img.save(img_path)

#     def save(self, *args, **kwargs):
#         super().save(*args, **kwargs)
#         self.resize_image()

#     def __str__(self):
#         return self.name
    
# class Category(models.Model):
#     name = models.CharField(max_length=100)
#     slug = models.SlugField(unique=True)

#     def get_absolute_url(self):
#         return reverse('category-detail', kwargs={'slug': self.slug})

#     def __str__(self):
#         return self.name
    

# class SubCategory(models.Model):
#     name = models.CharField(max_length=100)
#     slug = models.SlugField(unique=True)
#     category = models.ForeignKey(Category, on_delete=models.CASCADE, 
#     related_name='subcategories')

#     def get_absolute_url(self):
#         return reverse('subcategory-detail', kwargs={'slug': self.slug})

#     def __str__(self):
#         return self.name
    
# class Order(models.Model):
#     STATUS_NEW = 'new'
#     STATUS_PROCESSING = 'in_progress'
#     STATUS_READY = 'is_ready'
#     STATUS_COMPLETED = 'completed'

#     BUYING_TYPE_SELF = 'self'
#     BUYING_TYPE_DELIVERY = 'delivery'

#     STATUS_CHOICES = (
#         (STATUS_NEW, 'Новый Заказ'),
#         (STATUS_PROCESSING, 'Заказ в обработке'),
#         (STATUS_READY, 'Заказ готов'),
#         (STATUS_COMPLETED, 'Заказ выполнен'),
#     )

#     BUYING_TYPE_CHOICES = (
#         (BUYING_TYPE_SELF, 'Самовывоз'),
#         (BUYING_TYPE_DELIVERY, 'Доставка'),
#     )

#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField()
#     total_price = models.DecimalField(max_digits=10, decimal_places=2)
#     order_date = models.DateTimeField(auto_now_add=True)
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
#     buying_type = models.CharField(max_length=20, choices=BUYING_TYPE_CHOICES, default=BUYING_TYPE_SELF)

#     def __str__(self):
#         return f"Order of {self.quantity} {self.product.name}(s) on {self.order_date}"


# class Customer(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     address = models.TextField()
#     phone_number = models.CharField(max_length=20)

#     def __str__(self):
#         return self.name
    
# class Cart(models.Model):
#     customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
#     product = models.ManyToManyField(Product, through='CartItem')
    
#     def __str__(self):
#         return f"{self.quantity} {self.product.name}(s) in {self.customer.name}'s cart"



# class CartItem(models.Model):
#     cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField()
#     total_price = models.DecimalField(max_digits=10, decimal_places=2)

#     def __str__(self):
#         return f"{self.quantity} of {self.product.name} in {self.cart.customer.name}'s cart"

# class AddToCartView(models.Model):
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField()
#     total_price = models.DecimalField(max_digits=10, decimal_places=2)

#     def __str__(self):
#         return f"{self.quantity} of {self.product.name} added to cart"


# class Cart(models.Model):
#     customer = models.OneToOneField(Customer, on_delete=models.CASCADE)

#     def __str__(self):
#         return f"{self.customer.name}'s cart"


# # Create your models here.


from django.db import models
from django.urls import reverse
from PIL import Image


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def get_absolute_url(self):
        return reverse('category-detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='subcategories'
    )

    def get_absolute_url(self):
        return reverse('subcategory-detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )
    subcategory = models.ForeignKey(
        SubCategory,
        on_delete=models.CASCADE,
        related_name='products',
        null=True,
        blank=True
    )

    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    image1 = models.ImageField(upload_to='product_images/', null=True, blank=True)
    image2 = models.ImageField(upload_to='product_images/', null=True, blank=True)

    def get_absolute_url(self):
        return reverse('product-detail', kwargs={'slug': self.slug})

    def resize_image(self):
        for img_field in [self.image, self.image1, self.image2]:
            if img_field:
                img_path = img_field.path
                with Image.open(img_path) as img:
                    img.thumbnail((800, 800))
                    img.save(img_path)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.resize_image()

    def __str__(self):
        return self.name


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    address = models.TextField()
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Cart(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE)

    def get_total_price(self):
        return sum(item.total_price for item in self.items.all())

    def get_total_quantity(self):
        return sum(item.quantity for item in self.items.all())

    def __str__(self):
        return f"{self.customer.name}'s cart"


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        self.total_price = self.product.price * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity} of {self.product.name} in {self.cart.customer.name}'s cart"


class Order(models.Model):
    STATUS_NEW = 'new'
    STATUS_PROCESSING = 'in_progress'
    STATUS_READY = 'is_ready'
    STATUS_COMPLETED = 'completed'

    BUYING_TYPE_SELF = 'self'
    BUYING_TYPE_DELIVERY = 'delivery'

    STATUS_CHOICES = (
        (STATUS_NEW, 'Новый Заказ'),
        (STATUS_PROCESSING, 'Заказ в обработке'),
        (STATUS_READY, 'Заказ готов'),
        (STATUS_COMPLETED, 'Заказ выполнен'),
    )

    BUYING_TYPE_CHOICES = (
        (BUYING_TYPE_SELF, 'Самовывоз'),
        (BUYING_TYPE_DELIVERY, 'Доставка'),
    )

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    buying_type = models.CharField(max_length=20, choices=BUYING_TYPE_CHOICES, default=BUYING_TYPE_SELF)

    def save(self, *args, **kwargs):
        self.total_price = self.product.price * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order of {self.quantity} {self.product.name}(s) on {self.order_date}"
