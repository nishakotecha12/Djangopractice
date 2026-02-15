from django.shortcuts import render, HttpResponse

# Create your views here.
def login(request):
    print("Login view called")
    print("Request method:", request.method)
    return HttpResponse("<h1>this is login page</h1>")
