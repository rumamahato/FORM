from django.contrib import admin
from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):

    list_display = ('name','contact','email','subject','message','question')

    search_fields = ('name','email','contact','subject','message','question')

    fields = ('name','contact','email','subject','message','question','answer')

    def has_add_permission(self, request):
        return False