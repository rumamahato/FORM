from django.db import models

class User(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('Female', 'Female'),
    ]

    name = models.CharField(max_length=100)
    dob = models.DateField()
    address = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    contact = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name
