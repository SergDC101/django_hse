from ssl import CHANNEL_BINDING_TYPES

from django.db import models
from django.db.models import Model, DateField, CharField, TextField, IntegerField, DateTimeField, EmailField, \
    ImageField, ManyToManyField


# Create your models here.
class Tour(Model):
    name = CharField(max_length=100)
    description = TextField()
    date = DateField()
    price = IntegerField()
    location = CharField(max_length=200)
    image_path = ImageField(upload_to='upload_tour/', default=None,
                            blank=True, null=True, verbose_name="Фото")
    time_crete = DateTimeField(auto_now_add=True)
    time_update = DateTimeField(auto_now=True)


class Client(Model):
    fio = CharField(max_length=200)
    date_birth = DateField()
    email = EmailField()
    phone = CharField(max_length=11)
    time_crete = DateTimeField(auto_now_add=True)
    time_update = DateTimeField(auto_now=True)
    client_tour = ManyToManyField('ClientTour', blank=True, related_name='client_tour')

class ClientTour(Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, db_index=True)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE,db_index=True)
