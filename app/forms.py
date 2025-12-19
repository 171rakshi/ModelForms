from django import forms

from app.models import *

class TopicMF(forms.ModelForm):
    class Meta:
        model=Topic
        fields="__all__"


class WebPageMF(forms.ModelForm):
    class Meta:
        model=WebPage
        fields="__all__"

class AccessRecordMF(forms.ModelForm):
    class Meta:
        model=AccessRecord
        fields="__all__"