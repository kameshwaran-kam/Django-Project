from django.shortcuts import get_object_or_404, render,redirect
from .models import Cart, Product, User, Profile, Logindetails

# Create your views here.

def home(request):
    products = Product.objects.all()
    role = request.session.get('role')

    return render(request, 'home.html', {
        'products': products,
        'role': role
    })

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.get(email=email, password=password)

            request.session['user_id'] = user.id
            request.session['role'] = user.login  

            ip_address = get_client_ip(request)
            Logindetails.objects.create(user=user, ip_address=ip_address)

            return redirect('home')
        except User.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid email or password'})
    return render(request, 'login.html')

def signup_details(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')


        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html', {'error': 'Email already registered'})

        user = User.objects.create(
            full_name=name,
            email=email,
            password=password,
            login ="normal_login"
        )
        print(f"Created user: {user.full_name}") 
        
        return redirect('home') 

    return render(request, 'signup.html')


def signup(request):
    return render(request, 'signup.html')
    

def add_product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')

        Product.objects.create(
            name=name,
            price=price,
            description=description
        )

    return redirect('home')


def delete_product(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        product.delete()
    except Product.DoesNotExist:
        pass
    return redirect('home')

def edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    
    if request.method == 'POST':
        if request.POST.get('product_id'):
            product.name = request.POST.get('name')
            product.price = request.POST.get('price')
            product.description = request.POST.get('description', '')
            product.save()
            return redirect('home')
    
    return redirect('home')

def profile(request):
    return render(request, 'profile.html')

def update_profile(request):
    if request.method == 'POST':
        phone_number = request.POST.get('phone')
        address = request.POST.get('address')
        if request.FILES.get('profile_image'):
            profile_image = request.FILES['profile_image']

        Profile.objects.create(
            phone_number=phone_number,
            address=address,
            profile_image=profile_image
        )
    
    return redirect('home')

def cart_save(request,producrt_id):

    Product.objects.get(id=producrt_id)
    Cart.objects.create(
        user=User.objects.first(),
        product=Product.objects.get(id=producrt_id),
        quantity=1
    )
    return redirect('home')

def cart(request):
    cart_items = Cart.objects.all()
    return render(request, 'cart.html', {'cart_items': cart_items})



def save_ip_address(request):
    if request.method == 'POST':
        ip_address = get_client_ip(request)
        user = request.user
        Logindetails.objects.create(user=user, ip_address=ip_address)
def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def logout(request):
    return redirect('home')
