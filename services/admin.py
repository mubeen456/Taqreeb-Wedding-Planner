from django.contrib import admin
from .models import Service

# Register your models here.
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_date')
    list_display_links = ('id','title')
    search_fields = ('title',)

admin.site.register(Service, ServiceAdmin)