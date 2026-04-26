from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Brand(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return f'{self.name}'


class Car(models.Model):
    name = models.CharField(max_length=150)
    colour = models.CharField(max_length=30)
    image = models.ImageField(upload_to='images/')

    brand = models.ForeignKey(Brand,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.name}'
    
    
class Comments(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    car = models.ForeignKey(Car,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return f'{self.text}'
    