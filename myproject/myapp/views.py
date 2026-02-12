from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import Contact

def index(request):
    if request.method=="post":
        name=request.post.gat('name')
        email=request.post.gat('email')
        password=request.post.gat('password')
        # Contact = Contact(name=name, email=email, password=password)
        # contact.save()
        Contact.objects.create(name=name, email=email, password=password)
        # return redirect("Contact")
        # return render(request, "succese.html")
        return render(request, "index.html")
    
    # return HttpResponse("this is my first page")
# Create your views here.
