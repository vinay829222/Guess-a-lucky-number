from django.shortcuts import render

from django.http import HttpResponse
import random

# Create your views here.



def practice(request):
    lucky_number=random.randint(1,100)
    context={"lucky_number":lucky_number}
    return render(request,"practice.html",context)