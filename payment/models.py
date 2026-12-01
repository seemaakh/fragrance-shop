from django.db import models

# Create your models here.
from django.contrib.auth.models import User
from store.models import Product
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver 
import datetime

from django.db import models
from django.contrib.auth.models import User


# class ShippingAddress(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
#     recipient_name = models.CharField(max_length=255, null=False, blank=False)
#     contact_phone = models.CharField(
#         max_length=15,
#         null=False,
#         blank=False,
#         help_text="Enter a valid Nepali phone number starting with 98 followed by 8 digits."
#     )
#     delivery_address = models.TextField(null=False, blank=False)
#     city = models.CharField(max_length=255, null=False, blank=False)
#     province = models.CharField(
#         max_length=50,
#         choices=[
#             ('Koshi Province', 'Koshi Province'),
#             ('Madhesh Province', 'Madhesh Province'),
#             ('Bagmati Province', 'Bagmati Province'),
#             ('Gandaki Province', 'Gandaki Province'),
#             ('Lumbini Province', 'Lumbini Province'),
#             ('Karnali Province', 'Karnali Province'),
#             ('Sudurpashchim Province', 'Sudurpashchim Province'),
#         ],
#         null=False,
#         blank=False
#     )
#     instructions = models.TextField(null=True, blank=True)
#     payment_mode = models.CharField(
#         max_length=50,
#         choices=[
#             ('Cash on Delivery', 'Cash on Delivery'),
#         ],
#         null=False,
#         blank=False
#     )

# class ShippingAddress(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
#     recipient_name = models.CharField(max_length=255, null=False, blank=False)
#     contact_phone = models.CharField(
#         max_length=15,
#         null=False,
#         blank=False,
#         help_text="Enter a valid Nepali phone number starting with 98 followed by 8 digits."
#     )
#     delivery_address = models.TextField(null=False, blank=False)
#     city = models.CharField(max_length=255, null=False, blank=False)
#     province = models.CharField(
#         max_length=50,
#         choices=[
#             ('Koshi Province', 'Koshi Province'),
#             ('Madhesh Province', 'Madhesh Province'),
#             ('Bagmati Province', 'Bagmati Province'),
#             ('Gandaki Province', 'Gandaki Province'),
#             ('Lumbini Province', 'Lumbini Province'),
#             ('Karnali Province', 'Karnali Province'),
#             ('Sudurpashchim Province', 'Sudurpashchim Province'),
#         ],
#         null=False,
#         blank=False
#     )
#     instructions = models.TextField(null=True, blank=True)  # Optional field

#     class Meta:
#         verbose_name_plural = "Delivery Addresses"

#     def __str__(self):
#         return f"Delivery Address - {self.recipient_name} ({self.city}, {self.province})"

#     class Meta:
#         verbose_name_plural = "Delivery Address"

#     def __str__(self):
#         return f"Delivery Address - {self.recipient_name} ({self.city}, {self.province})"

class ShippingAddress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    recipient_name = models.CharField(max_length=255, null=False, blank=False)
    contact_phone = models.CharField(
        max_length=15,
        null=False,
        blank=False,
        help_text="Enter a valid Nepali phone number starting with 98 followed by 8 digits."
    )
    delivery_address = models.TextField(null=False, blank=False)
    city = models.CharField(max_length=255, null=False, blank=False)
    province = models.CharField(
        max_length=50,
        choices=[
            ('Koshi Province', 'Koshi Province'),
            ('Madhesh Province', 'Madhesh Province'),
            ('Bagmati Province', 'Bagmati Province'),
            ('Gandaki Province', 'Gandaki Province'),
            ('Lumbini Province', 'Lumbini Province'),
            ('Karnali Province', 'Karnali Province'),
            ('Sudurpashchim Province', 'Sudurpashchim Province'),
        ],
        null=False,
        blank=False
    )
    instructions = models.TextField(null=True, blank=True)  # Optional field

    class Meta:
        verbose_name_plural = "Shipping Addresses"

    def __str__(self):
        return f"Shipping Address - {self.recipient_name} ({self.city}, {self.province})"


	
# Create a user Shipping Address by default when user signs up
def create_shipping(sender, instance, created, **kwargs):
	if created:
		user_shipping = ShippingAddress(user=instance)
		user_shipping.save()

# Automate the profile thing
post_save.connect(create_shipping, sender=User)

# Create Order Model
class Order(models.Model):
    # Foreign Key
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=250)
    contact_no = models.CharField(max_length=250)
    shipping_address = models.TextField(max_length=15000)
    amount_paid = models.DecimalField(max_digits=7, decimal_places=2)
    date_ordered = models.DateTimeField(auto_now_add=True)    
    shipped = models.BooleanField(default=False)
    date_shipped = models.DateTimeField(blank=True, null=True)
    
    # New payment_method field
    PAYMENT_METHOD_CHOICES = [
		('Cash_on_delivery', 'Cash on Delivery'),
     
    ]
    payment_method = models.CharField(
        max_length=50,
        choices=PAYMENT_METHOD_CHOICES,
        default='Cash on Delivery',
    )

    def __str__(self):
        return f"Order #{self.id} by {self.user.username if self.user else 'Guest'}"




# Auto Add shipping Date
@receiver(pre_save, sender=Order)
def set_shipped_date_on_update(sender, instance, **kwargs):
	if instance.pk:
		now = datetime.datetime.now()
		obj = sender._default_manager.get(pk=instance.pk)
		if instance.shipped and not obj.shipped:
			instance.date_shipped = now

# Create Order Items Model
class OrderItem(models.Model):
	# Foreign Keys
	order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True)
	product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

	quantity = models.PositiveBigIntegerField(default=1)
	price = models.DecimalField(max_digits=7, decimal_places=2)


	def __str__(self):
		return f'Order Item - {str(self.id)}'

