from django.shortcuts import render

def home(request):
    return render(request, "blocks/index.html")

def about(request):
    return render(request, "blocks/about.html")