from django.shortcuts import render
from django.http import HttpResponse
def index(request):
    return render(request, 'base.html')

def about(request):
    return HttpResponse("this is mt page")

def Product_List(request):
    return HttpResponse("this is mt page")

def Product_detail(request):
    return HttpResponse("this is mt page")

def cart(request):
    return HttpResponse("this is mt page")

def checkout(request):
    return HttpResponse("this is mt page")


# Create your views here.
