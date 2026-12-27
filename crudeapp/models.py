from django.db import models

class User(models.Model):

    name = models.CharField(max_length=50)
    contact = models.CharField(max_length=10)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    email = models.EmailField(max_length=100)
    question = models.TextField(blank=True, null=True)
    answer = models.TextField(blank=True, null=True)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
    