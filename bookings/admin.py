from django.contrib import admin
from .models import Booking

# Register your models here.class 
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'email', 'venue_title', 'amount', 'created_date')
    list_display_links = ('id','first_name')
    search_fields = ('first_name',)


admin.site.register(Booking, BookingAdmin)