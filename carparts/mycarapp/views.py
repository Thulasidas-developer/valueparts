from django.shortcuts import render,redirect
from .models import Product
from django.contrib import messages 
from django.contrib.auth import authenticate , login ,logout
from .forms import SignUpForm


def home(request):
    
    return render(request,'index.html')

def product(request):
    products = Product.objects.all()
    return render(request, 'product.html', {'products': products})


def productview(request,pk):
    product = Product.objects.get(id=pk)
    return render(request,'productview.html',{'product':product})

def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)

        if user is not  None:
            login (request,user)
            messages.success(request,'Login Sucessfully')
            return redirect('home')
        else:
            messages.success(request,("Error"))
     
            return redirect('login')
    else:
        return render(request,'login.html',{})


def logout_user(request):
    logout(request)
    messages.success(request,'Log out Sucessfully')
    return redirect ('home')




def register_user(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            
            username = form.cleaned_data['username']
            raw_password = form.cleaned_data['password1']
            
            user = authenticate(username=username, password=raw_password)
            login(request, user)

            messages.success(request, 'Registered Successfully!')
            return redirect('home')

        else:
            messages.error(request, 'Registration Failed! Please Retry.')
            return redirect('register')

    else:
        form = SignUpForm()
        return render(request, 'register.html', {'form': form})






def interior(request):
    interor_product = Product.objects.filter(category = 'interior')
    return render(request,'interior.html',{'products':interor_product})
def exterior(request):

    exterior_product = Product.objects.filter(category ='exterior')
    return render(request,'exterior.html',{'products':exterior_product})
def spareparts(request):
    spareparts_product = Product.objects.filter(category = 'spareparts')

    return render(request,'spareparts.html',{'products':spareparts_product})
def wheels(request):
    wheels_product = Product.objects.filter(category = 'wheels')
    return render(request,'wheels.html',{'products':wheels_product})








def cart(request):
    return render(request,'cart.html')

def about(request):
    return render(request,'about.html')