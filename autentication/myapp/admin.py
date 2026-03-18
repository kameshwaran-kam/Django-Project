from django.contrib import admin
from .models import User, Product, Profile, Cart, Logindetails

admin.site.register(User)
admin.site.register(Product)
admin.site.register(Profile)
admin.site.register(Cart)
admin.site.register(Logindetails)