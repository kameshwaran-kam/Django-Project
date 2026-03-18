from django.db import models

# Create your models here.

class User(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(("Email Address"), max_length=254)
    password = models.CharField(max_length=20)
    login =models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    def __str__(self):
        return super().__str__()
    
class Product(models.Model):
    name =models.CharField(max_length=100)
    price= models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    def __str__(self):
        return super().__str__()
    
class Profile(models.Model):
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    def __str__(self):
        return super().__str__()

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    def __str__(self):
        return super().__str__()
    
class Logindetails(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    def __str__(self):
        return super().__str__(

        )