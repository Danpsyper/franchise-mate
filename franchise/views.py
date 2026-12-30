from django.shortcuts import render

def index(request):
    return render(request, "franchise/index.html", {"name": "world"})
