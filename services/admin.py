from django.contrib import admin
from .models import Service

# Register your models here.
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_date', 'is_featured')
    list_display_links = ('id','title')
    search_fields = ('title',)
    list_editable = ('is_featured',)

admin.site.register(Service, ServiceAdmin)