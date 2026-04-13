from django.shortcuts import render
from django.http import HttpResponse
from .models import Post

# Create your views here.

def home(request):
    posts = Post.objects.all()
    return render(request, 'blog/home.html',{ 'posts': posts})

def about(request):
    return HttpResponse("This is the about page")
def contact(request):
    return HttpResponse("This is the contact page")
def profile(request):
    user = {
        "name": "losika",
        "age":22,
        "skills":["python","djanggo","fastapi"]
    }

    return render(request,"blog/profile.html",{"user":user})
