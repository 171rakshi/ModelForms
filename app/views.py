from django.shortcuts import render
from django.http import HttpResponse

from app.forms import *
# Create your views here.
def insert_topic(request):
    ETMFO=TopicMF()
    d={'ETMFO':ETMFO}
    if request.method=="POST":
        TMFDO=TopicMF(request.POST)
        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('data is created')
        else:
            return HttpResponse('invalid')

    return render(request,'insert_topic.html',d)

def insert_webpage(request):
    EWMFO=WebPageMF()
    d={'EWMFO':EWMFO}
    if request.method=="POST":
        WMFDO=WebPageMF(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('webpage created')
        else:
            return HttpResponse('invalid')
    return render(request,'insert_webpage.html',d)

def insert_access(request):
    EAMFO=AccessRecordMF()
    d={'EAMFO':EAMFO}
    if request.method=="POST":
        AMFDO=AccessRecordMF(request.POST)
        if AMFDO.is_valid():
            AMFDO.save()
            return HttpResponse('access created')
        else:
            return HttpResponse('invalid')
    return render(request,'insert_access.html',d)
