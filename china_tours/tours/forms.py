import os.path

from django import forms
from django.forms import TextInput

from .models import Tour, Client


class TourForm(forms.ModelForm):
    name = forms.CharField(max_length=255, label="Название", widget=forms.TextInput(attrs={"class": "form-control"}))
    description = forms.CharField(widget=forms.Textarea(attrs={"class": "form-control"}), label="Описание")
    date = forms.DateField(label="Дата", input_formats=['%Y-%m-%d'],
                           widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}))
    price = forms.IntegerField(label="Цена", widget=TextInput(attrs={"class": "form-control"}))
    location = forms.CharField(max_length=255, label="Локация", widget=forms.TextInput(attrs={"class": "form-control"}))
    image_path = forms.FileField(required=True)

    class Meta:
        model = Tour
        fields = ['name', 'description', 'date',
                  'price', 'location', 'image_path', ]


class ClientForm(forms.ModelForm):
    fio = forms.CharField(max_length=255, label="ФИО", widget=forms.TextInput(attrs={"class": "form-control"}))
    date_birth = forms.DateField(label="Дата рождения", input_formats=['%Y-%m-%d'],
                                 widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}))
    email = forms.EmailField(label="Email", widget=forms.TextInput(attrs={"class": "form-control"}))
    phone = forms.CharField(max_length=11, label="Номер телефона",
                            widget=forms.TextInput(attrs={"class": "form-control"}))

    class Meta:
        model = Client
        fields = ['fio', 'date_birth', 'email', 'phone', ]
