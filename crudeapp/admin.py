
from django.contrib import admin
from .models import User

admin.site.register(User)

admin.site.site_title = "Portfolio"
admin.site.site_header = "Ruma Mahato"
admin.site.index_title = "Welcome to my Portfolio Admin Panel"
