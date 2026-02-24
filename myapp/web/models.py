from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    physics = models.IntegerField()
    chemistry = models.IntegerField()
    maths = models.IntegerField()
    cutoff = models.FloatField()

    def __str__(self):
        return self.name

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name
