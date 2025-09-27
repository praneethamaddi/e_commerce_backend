from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LoginForm
from .models import Product
# website/views.py (imports near top)
from django.contrib import messages
from .forms import LoginForm, ContactForm  # ensure ContactForm imported
from .models import Product, ContactInquiry


def root_redirect(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            # Authenticate via username (default USERNAME_FIELD)
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid username or password.")
    return render(request, 'website/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'website/dashboard.html')

@login_required
def products_page(request):
    products = Product.objects.filter(available=True).order_by('-created_at')
    return render(request, 'website/products.html', {'products': products})

def about_page(request):
    return render(request, 'website/about.html')

def contact_page(request):
    """
    Display contact form and save submissions to ContactInquiry.
    """
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            ContactInquiry.objects.create(
                name=cd['name'],
                email=cd['email'],
                subject=cd.get('subject', ''),
                message=cd['message']
            )
            messages.success(request, "Thanks — your message has been received. We'll get back to you soon.")
            return redirect('contact')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ContactForm()
    return render(request, 'website/contact.html', {'form': form})

@login_required
def cart_page(request):
    return render(request, 'website/cart.html')

