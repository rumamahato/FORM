from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):

    list_display = ('name','contact', 'email', 'subject','message','question','is_published',)

    list_filter = ('is_published',)

    search_fields = ('name','email','contact','subject','message','question',)
    fields = ('name', 'contact', 'email', 'subject','message','question','answer','is_published',)

def has_add_permission(self, request):
    return False