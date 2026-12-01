from django.db import models
import datetime
from django.contrib.auth.models import User
from django.db.models.signals import post_save

from django.db import models
from django.contrib.auth.models import User

## Updated Customer Profile Model
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_modified = models.DateTimeField(auto_now=True)  # Keep the same
    phone1 = models.CharField(max_length=20, default="")  # Default value added for migration
    phone2 = models.CharField(max_length=20, blank=True, null=True)  # Alternate phone, optional
    address1 = models.CharField(max_length=200, default="")  # Default value added for migration
    address2 = models.CharField(max_length=200, blank=True, null=True)  # Additional address, optional
    province = models.CharField(
        max_length=200,
        choices=[
            ('Koshi Province', 'Koshi Province'),
            ('Madhesh Province', 'Madhesh Province'),
            ('Bagmati Province', 'Bagmati Province'),
            ('Gandaki Province', 'Gandaki Province'),
            ('Lumbini Province', 'Lumbini Province'),
            ('Karnali Province', 'Karnali Province'),
            ('Sudurpashchim Province', 'Sudurpashchim Province')
        ],
        default='Bagmati Province'  # Default province
    )
    city = models.CharField(max_length=200, default="")  # Default value added for migration
    landmark = models.CharField(max_length=200, blank=True, null=True)  # Nearby landmark, optional
    old_cart = models.CharField(max_length=200, blank=True, null=True)  # Keep old cart the same

    def __str__(self):
        return self.user.username


# Create a user Profile by default when user signs up
def create_profile(sender, instance, created, **kwargs):
	if created:
		user_profile = Profile(user=instance)
		user_profile.save()

# Automate the profile thing
post_save.connect(create_profile, sender=User)

# Categories of Products
class Category(models.Model):
	name = models.CharField(max_length=50)

	def __str__(self):
		return self.name
	class Meta:
		verbose_name_plural = 'categories'


# Customers
class Customer(models.Model):
	first_name = models.CharField(max_length=50)
	last_name = models.CharField(max_length=50)
	phone = models.CharField(max_length=10)
	email = models.EmailField(max_length=100)
	password = models.CharField(max_length=100)


	def __str__(self):
		return f'{self.first_name} {self.last_name}'

# All of our Products
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(default=0, decimal_places=2, max_digits=20)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.TextField(default='', blank=True, null=True)
    image = models.ImageField(upload_to='uploads/product/')
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0, decimal_places=2, max_digits=20)
    is_best_selling = models.BooleanField(default=False)  # New field

    def __str__(self):
        return self.name


	

# Customer Orders
class Order(models.Model):
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
	quantity = models.IntegerField(default=1)
	address = models.CharField(max_length=100, default='', blank=True)
	phone = models.CharField(max_length=20, default='', blank=True)
	date = models.DateField(default=datetime.datetime.today)
	status = models.BooleanField(default=False)

	def __str__(self):
		return self.product
	







class QuizQuestion(models.Model):
    question = models.CharField(max_length=200)
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    option_4 = models.CharField(max_length=100)

    def __str__(self):
        return self.question



