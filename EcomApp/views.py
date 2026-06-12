from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm

from .forms import *
from .models import *


def registerPage(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    form = RegisterForm()
    context = {
        'form': form, 
        'form_title': 'Registration Form', 
        'btn': 'Register'
        }
    return render(request, 'auth/auth-base-form.html', context)


def loginPage(request):
    if request.method == 'POST':
        form = LoginForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    form = LoginForm()
    context = {
        'form': form, 
        'form_title': 'Login Form', 
        'btn': 'Login'
        }
    return render(request, 'auth/auth-base-form.html', context)


def logoutPage(request):
    logout(request)
    return redirect('login')


@login_required
def dashboardPage(request):
    product_data = ProductModel.objects.all()
    order_data = OrderModel.objects.all()

    context = {
        'product_data': product_data, 
        'order_data': order_data
        }
    return render(request, 'pages/dashboard.html', context)


@login_required
def adminProfilePage(request):
    try:
        user = AdminProfileModel.objects.get(user=request.user)
    except AdminProfileModel.DoesNotExist:
        user = AdminProfileModel.objects.create(user=request.user)

    if request.method == 'POST':
        form = AdminProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = AdminProfileForm(instance=user)
    context = {
        'form': form, 
        'form_title': 'Admin Profile', 
        'btn': 'Update'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def customerProfilePage(request):
    try:
        user = CustomerProfileModel.objects.get(user=request.user)
    except CustomerProfileModel.DoesNotExist:
        user = CustomerProfileModel.objects.create(user=request.user)

    if request.method == 'POST':
        form = CustomerProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = CustomerProfileForm(instance=user)
    context = {
        'form': form, 
        'form_title': 'Customer Profile', 
        'btn': 'Update'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def addCategoryPage(request):
    if request.user.user_type == "Admin":
        if request.method == 'POST':
            form = CategoryForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('dashboard')

    form = CategoryForm()
    context = {
        'form': form, 
        'form_title': 'Add Category', 
        'btn': 'Submit'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def editCategoryPage(request, id):
    category = CategoryModel.objects.get(id=id)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = CategoryForm(instance=category)
    context = {
        'form': form, 
        'form_title': 'Edit Category', 
        'btn': 'Update'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def deleteCategoryPage(request, id):
    CategoryModel.objects.get(id=id).delete()
    return redirect('dashboard')


@login_required
def addProductPage(request):
    admin_user = AdminProfileModel.objects.get(user=request.user)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = admin_user
            data.save()
            return redirect('dashboard')

    form = ProductForm()
    context = {
        'form': form, 
        'form_title': 'Add Product', 
        'btn': 'Submit'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def editProductPage(request, id):
    product = ProductModel.objects.get(id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = ProductForm(instance=product)
    context = {
        'form': form, 
        'form_title': 'Edit Product', 
        'btn': 'Update'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def deleteProductPage(request, id):
    ProductModel.objects.get(id=id).delete()
    return redirect('dashboard')


@login_required
def viewProductPage(request, id):
    product = ProductModel.objects.get(id=id)
    reviews = ReviewModel.objects.filter(product=product)

    context = {
        'product': product, 
        'reviews': reviews
        }
    return render(request, 'pages/view-product.html', context)


@login_required
def orderProductPage(request, id):
    product = ProductModel.objects.get(id=id)
    customer = CustomerProfileModel.objects.get(user=request.user)

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.customer = customer
            data.product = product
            data.save()
            return redirect('my_orders')

    form = OrderForm()
    context = {
        'form': form, 
        'form_title': 'Order Product', 
        'btn': 'Order'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def myOrdersPage(request):
    customer = CustomerProfileModel.objects.get(user=request.user)
    data = OrderModel.objects.filter(customer=customer)

    context = {
        'data': data
        }
    return render(request, 'pages/my-orders.html', context)


@login_required
def reviewPage(request, id):
    product = ProductModel.objects.get(id=id)
    customer = CustomerProfileModel.objects.get(user=request.user)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.customer = customer
            data.product = product
            data.save()
            return redirect('view_product', id=id)

    form = ReviewForm()
    context = {
        'form': form, 
        'form_title': 'Review Product', 
        'btn': 'Submit'
        }
    return render(request, 'base/base-form.html', context)