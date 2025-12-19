from urllib import request
from django.shortcuts import render
from django.http import HttpResponse

from app.models import *
# Create your views here.
def insert_topic(request):
    if request.method=="POST":
        tn=request.POST["tn"]
        TTO=Topic.objects.get_or_create(topic_name=tn)
        if TTO[1]:
            return HttpResponse('Topic is created')
        else:
            return HttpResponse('Topic is already present')
    return render(request,'insert_topic.html')
def display_topic(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    return render(request,'display_topic.html',d)

def insert_webpage(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}

    if request.method=="POST":
        tn=request.POST["tn"]
        n=request.POST["n"]
        u=request.POST["u"]
        e=request.POST["e"]
        TO=Topic.objects.get(topic_name=tn)
        TWO=WebPage.objects.get_or_create(topic_name=TO,name=n,url=u,email=e)
        if TWO[1]:
            return HttpResponse('webpage is created')
        QLWO=WebPage.objects.all()
        d={'QLWO':QLWO}
        return render(request,'display_webpage.html',d)

           
    return render(request,'insert_webpage.html',d)

def display_webpage(request):
    QLWO=WebPage.objects.all()
    d={'QLWO':QLWO}
    return render(request,'display_webpage.html',d)

def insert_accessrecord(request):
    QLWO=WebPage.objects.all()
    d={'QLWO':QLWO}
    if request.method=="POST":
        id=request.POST["n"]
        WO=WebPage.objects.get(id=id)
        a=request.POST["a"]
        d=request.POST["d"]
        TAO=AccessRecord.objects.get_or_create(name=WO,author=a,date=d)
        if TAO[1]:
            return HttpResponse('Accessrecord is created')
        else:
            return HttpResponse('Accessrecord already exists')
    return render(request,'insert_accessrecord.html',d)


def select_multiple_topics(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    if request.method=='POST':
        STL=request.POST.getlist('tn')
        EWQS=WebPage.objects.none()
        for TO in STL:
            EWQS=EWQS | WebPage.objects.filter(topic_name=TO)
        d1={'QLWO':EWQS}
        return render(request,'display_webpage.html',d1)
    
    return render(request,'select_multiple_topics.html',d)

def checkbox(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    return render(request,'checkbox.html',d)

def radio(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    return render(request,'radio.html',d)