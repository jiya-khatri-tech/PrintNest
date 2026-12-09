from django.conf import settings
from django.db import models


class WebAddress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="web_addresses",
    )
    label = models.CharField(max_length=40, blank=True)
    full_name = models.CharField(max_length=160)
    phone = models.CharField(max_length=32)
    address_line_1 = models.CharField(max_length=255)
    address_line_2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=2)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "web_addresses"
        ordering = ["-is_default", "id"]

    def __str__(self):
        return f"{self.full_name}, {self.city}"


class WebOrder(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        SHIPPED = "shipped", "Shipped"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    class PaymentStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        FAILED = "failed", "Failed"
        REFUNDED = "refunded", "Refunded"

    number = models.CharField(max_length=32, unique=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="web_orders",
    )
    shipping_address = models.ForeignKey(
        WebAddress,
        on_delete=models.PROTECT,
        related_name="shipping_orders",
    )
    billing_address = models.ForeignKey(
        WebAddress,
        on_delete=models.PROTECT,
        related_name="billing_orders",
        null=True,
        blank=True,
    )
    status = models.CharField(
        max_length=12, choices=Status.choices, default=Status.PENDING
    )
    payment_status = models.CharField(
        max_length=10,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    shipping_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )
    tax = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "web_orders"
        ordering = ["-created_at"]

    def __str__(self):
        return self.number


class WebOrderItem(models.Model):
    order = models.ForeignKey(
        WebOrder, on_delete=models.CASCADE, related_name="items"
    )
    product = models.ForeignKey(
        "catalog.WebProduct",
        on_delete=models.PROTECT,
        related_name="web_order_items",
    )
    product_name = models.CharField(max_length=160)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "web_order_items"

    def __str__(self):
        return f"{self.product_name} x {self.quantity}"
