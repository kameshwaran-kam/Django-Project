"""
URL configuration for autentication project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp.views import home,login,signup,add_product,signup_details,delete_product, edit_product,profile, update_profile,cart,cart_save

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home, name='home'),
    path('login/', login, name='login'),
    path('signup/', signup, name='signup'),
    path('add_product/', add_product, name='add_product'),
    path('signup_details/', signup_details, name='signup_details'),
    path('delete_product/<int:product_id>/', delete_product, name='delete_product'),
    path('edit_product/<int:id>/', edit_product, name='edit_product'),
    path('profile/', profile, name='profile'),
    path('update_profile/', update_profile, name='update_profile'),
    path('cart_save/<int:product_id>/', cart_save, name='cart_save'),
    path('cart/', cart, name='cart'),
]
