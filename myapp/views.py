
from django.shortcuts import render 

#create your views here
def home(request):
    return render(request,"home.html")
def contact(request):
    if request.method =="post":
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')
        print("Contact message saved")
        print(name,email,message)
        
    return render (request, "contact.html",{"name":name})
    #when a user just visits the page(GET)
    return render (request,"contact.html")