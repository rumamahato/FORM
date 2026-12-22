from django.db import models

class User(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=10)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    def __str__(self):
        return self.name