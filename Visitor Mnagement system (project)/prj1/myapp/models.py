# models.py

from django.db import models


class Visitor(models.Model):

    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    purpose = models.CharField(max_length=200)
    visitorphoto = models.ImageField(upload_to='visitor_photos/')
    entry_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name