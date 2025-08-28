from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=150, null=False)
    last_name = models.CharField(max_length=200, null=False)
    email = models.CharField(max_length=150, null=False)
    address = models.JSONField(null=True)

class Order(models.Model):
    customer = models.ForeignKey("shop.Customer", on_delete=models.CASCADE)
    order_date = models.DateField(null=False)
    remark = models.TextField(null=True)

class OrderItem(models.Model):
    order = models.ForeignKey("shop.Order", on_delete=models.CASCADE)
    product = models.ForeignKey("shop.Product", on_delete=models.CASCADE)
    amount = models.IntegerField(default=1, null=False)

class Cart(models.Model):
    customer = models.ForeignKey("shop.Customer", on_delete=models.CASCADE)
    create_date = models.DateTimeField(null=False)
    expired_in = models.IntegerField(default=60, null=False)

class CartItem(models.Model):
    cart = models.ForeignKey("shop.Cart", on_delete=models.CASCADE)
    product = models.ForeignKey("shop.Product", on_delete=models.CASCADE)
    amount = models.IntegerField(default=1, null=False)

class ProductCategory(models.Model):
    name = models.CharField(max_length=150, null=False)

class Product(models.Model):
    name = models.CharField(max_length=150, null=False)
    description = models.TextField(null=True)
    remaining_amount = models.IntegerField(default=0, null=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    categories = models.ManyToManyField("shop.ProductCategory")
class Payment(models.Model):
    order = models.OneToOneField("shop.Order", on_delete=models.CASCADE)
    payment_date = models.DateField(null=False)
    remark = models.TextField(null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0, null=False)

class PaymentItem(models.Model):
    payment = models.ForeignKey("shop.Payment", on_delete=models.CASCADE)
    order_item = models.OneToOneField("shop.OrderItem", on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=False)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0, null=False)

class PaymentMethod(models.Model):
    QR =  "QR"
    CREDIT = "CD"
    PAYMENT_METHOD = {
        QR: "QR",
        CREDIT: "CREDIT"
    }
    payment = models.ForeignKey("shop.Payment", on_delete=models.CASCADE)
    method = models.CharField(max_length=2, choices=PAYMENT_METHOD, null=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=False)