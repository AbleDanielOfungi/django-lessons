#from django.http import 

from django.shortcuts import render

def homePage(request):
   # return HttpResponse("Hello This is Home Page")
   return render(request, 'home.html')

def about(request):
   # return HttpResponse('This is About Us Page')
   return render(request, 'about.html')