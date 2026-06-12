from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUserModel(AbstractUser):
    USER_TYPE = [
        ("Admin", "Admin"),
        ("Customer", "Customer"),
    ]

    display_name = models.CharField(max_length=50, null=True)
    user_type = models.CharField(choices=USER_TYPE, max_length=50, null=True)

    def __str__(self):
        return self.username


class AdminProfileModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE)
    store_name = models.CharField(max_length=100, null=True)
    store_address = models.CharField(max_length=100, null=True)
    store_contact = models.CharField(max_length=50, null=True)

    def __str__(self):
        return self.store_name


class CustomerProfileModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE)
    address = models.CharField(max_length=100, null=True)
    contact = models.CharField(max_length=50, null=True)

    def __str__(self):
        return self.user.username


class CategoryModel(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.category_name


class ProductModel(models.Model):
    user = models.ForeignKey(AdminProfileModel, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    price = models.IntegerField()
    stock = models.IntegerField()
    description = models.TextField()
    product_image = models.ImageField(upload_to='product/')

    def __str__(self):
        return self.product_name


class OrderModel(models.Model):
    PAYMENT_METHOD = [
        ("Bkash", "Bkash"),
        ("Nagad", "Nagad"),
        ("Cash", "Cash"),
    ]

    PAYMENT_STATUS = [
        ("Pending", "Pending"),
        ("Paid", "Paid"),
    ]

    customer = models.ForeignKey(CustomerProfileModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    payment_method = models.CharField(choices=PAYMENT_METHOD, max_length=50)
    transaction_details = models.CharField(max_length=100)
    payment_status = models.CharField(choices=PAYMENT_STATUS, max_length=50, default="Pending")

    def __str__(self):
        return self.customer.user.username


class ReviewModel(models.Model):
    customer = models.ForeignKey(CustomerProfileModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    review = models.CharField(max_length=100)
    rating = models.IntegerField()
    comments = models.TextField()

    def __str__(self):
        return self.product.product_name