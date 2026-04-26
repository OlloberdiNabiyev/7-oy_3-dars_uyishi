from django.http import HttpRequest
from django.shortcuts import render,redirect
from .models import *
from .forms import CarForm,BrandForm, ComentForm

def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        'brands':brands,
        'cars':cars

    }

    return render(request,'index.html',context)

def car_detail(request,id):
    car = Car.objects.get(id=id)

    context = {
        'car':car
    }

    return render(request,'car_detail.html',context)

def filter_car(request,brand_id):
    brands = Brand.objects.all()
    cars = Car.objects.filter(brand_id=brand_id)

    context = {
        'brands':brands,
        'cars':cars
    }

    return render(request,'index.html',context)

def add_brand(request: HttpRequest):
    if request.method == 'POST':
        form = BrandForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')

    
    context = {
        'form':form
    }

    return render(request,'add.html',context)

def update_brand(request: HttpRequest, id: int):
    brand = Brand.objects.get(id=id)

    if request.user.is_staff:

        if request.method == 'POST':
            form = BrandForm(data=request.POST, instance=brand)
            if form.is_valid():
                form.save()
                return redirect('home')
        else:
            form = BrandForm(instance=brand)
    else:
        return redirect('home')

    context = {
        'form': form
    }

    return render(request, 'add.html', context)
def add_car(request: HttpRequest):
    if request.user.is_staff:
        form = CarForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        return redirect('home')
    return render(request, 'add.html', {'form': form})

def update_car(request: HttpRequest, id: int):
    car = Car.objects.get(id=id)

    if request.user.is_staff:

        if request.method == 'POST':
            form = CarForm(data=request.POST, files=request.FILES, instance=car)
            if form.is_valid():
                form.save()
                return redirect('home')
        else:
            form = CarForm(instance=car)
    else:
        return redirect('home')
    context = {
        'form': form
    }

    return render(request, 'add.html', context)

def delete_car(request,id:int):
    car = Car.objects.get(id=id)
    if request.user.is_staff:
        if request.method == 'POST':
            car.delete()
            return redirect('home')
        
    else:
        return redirect('home')

    return render(request,'confirm.html',{'car':car})

def delete_brand(request,id:int):
    brand = Brand.objects.get(id=id)

    if request.user.is_staff:
        if request.method == 'POST':
            brand.delete()
            return redirect('home')
        
    else:
        return redirect('home')
    
    return render(request,'confirm2.html',{'brand':brand})



def add_comment(request: HttpRequest):
    form = ComentForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'add.html', {'form': form})