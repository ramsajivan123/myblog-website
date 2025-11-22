from django.shortcuts import render,redirect
from blog.models import Post,Category
# from django.contrib.auth import authenticate,login,logout
# from django.contrib.auth.models import User, auth
# Create your views here.

def index_page(request):
    #load all the post from db(10)
    posts = Post.objects.all()[:5]
    cats = Category.objects.all()
    
    data = {
        'info':posts,
        'cats':cats
        }
    return render(request,"index.html",data)

def navigation_bar(request):
    return render(request,"navigation.html")

def category(request):
    cats = Category.objects.all()
    data = {
        'cats':cats
        }
    return render(request,"category.html",data)

def read_more(request,url):
    view = Post.objects.get(url = url)
    
    return render(request,"posts.html",{'post':view})

def test_boot(request):
    
    return render(request,"testBootstep.html",)

def home_page(request):
    #load all the post from db(10)
    posts = Post.objects.all()[:5]
    cats = Category.objects.all()
    
    data = {
        'info':posts,
        'cats':cats
        }
    return render(request,"home.html",data)
