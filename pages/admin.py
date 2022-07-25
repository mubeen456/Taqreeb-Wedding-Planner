from os import O_NONBLOCK
from django.contrib import admin
from .models import Team, Contact, Review, Image
from django.utils.html import format_html

# Register your models here.

class TeamAdmin(admin.ModelAdmin):
    def thumbnail(self, object):
        return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))

    thumbnail.short_description = 'photo'
    list_display = ('id', 'thumbnail', 'first_name', 'designation', 'created_date')
    list_display_links = ('id','first_name',)
    search_fields = ('first_name', 'designation')
    list_filter= ('designation',)

# class ServiceAdmin(admin.ModelAdmin):
#     list_display = ('id', 'service_name', 'created_date')
#     list_display_links = ('id','service_name',)
#     search_fields = ('service_name',)

# class VenueAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 5px;" />'.format(object.venue_photo.url))

#     thumbnail.short_description = 'venue photo'
#     list_display = ('id', 'thumbnail','venue_title', 'city', 'state', 'created_date', 'is_featured')
#     list_display_links = ('venue_title', 'thumbnail' )
#     search_fields = ('city', 'venue_title', 'state')
#     list_editable = ('is_featured',)
#     list_filter = ('city', 'state')

class ContactAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email','subject', 'message' , 'created_date')
    list_display_links = ('id','name')
    search_fields = ('name',)

class ReviewAdmin(admin.ModelAdmin):
    def thumbnail(self, object):
        return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
    thumbnail.short_description = 'photo'
    list_display = ('id', 'thumbnail', 'bride_name', 'groom_name', 'city', 'description', 'created_date', 'is_featured' )
    list_display_links = ('id','bride_name', 'groom_name')
    search_fields = ('city', 'bride_name', 'groom_name', 'city')
    list_editable = ('is_featured',)

class ImageAdmin(admin.ModelAdmin):
    def thumbnail(self, object):
        return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
    thumbnail.short_description = 'photo'
    list_display = ('id', 'thumbnail', 'title', 'created_date', 'is_featured')
    list_display_links = ('id','title')
    search_fields = ('title',)
    list_editable = ('is_featured',)

# class DecoratorAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
#     thumbnail.short_description = 'photo'
#     list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
#     list_display_links = ('id','title')
#     search_fields = ('title',)
#     list_editable = ('is_featured',)

# class MakeupAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
#     thumbnail.short_description = 'photo'
#     list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
#     list_display_links = ('id','title')
#     search_fields = ('title',)
#     list_editable = ('is_featured',)

# class WeddingPlannerAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
#     thumbnail.short_description = 'photo'
#     list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
#     list_display_links = ('id','title')
#     search_fields = ('title',)
#     list_editable = ('is_featured',)

# class MehndiAdmin(admin.ModelAdmin):
    # def thumbnail(self, object):
    #     return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
    # thumbnail.short_description = 'photo'
    # list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
    # list_display_links = ('id','title')
    # search_fields = ('title',)
    # list_editable = ('is_featured',)

# class PanditAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
#     thumbnail.short_description = 'photo'
#     list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
#     list_display_links = ('id','title')
#     search_fields = ('title',)
#     list_editable = ('is_featured',)

# class DJAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
#     thumbnail.short_description = 'photo'
#     list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
#     list_display_links = ('id','title')
#     search_fields = ('title',)
#     list_editable = ('is_featured',)

# class TransportAdmin(admin.ModelAdmin):
#     def thumbnail(self, object):
#         return format_html('<img src="{}" width="40" height="40" style="border-radius: 10px;" />'.format(object.photo.url))
#     thumbnail.short_description = 'photo'
#     list_display = ('id', 'title', 'thumbnail', 'booked_for', 'created_date', 'is_featured')
#     list_display_links = ('id','title')
#     search_fields = ('title',)
#     list_editable = ('is_featured',)

admin.site.register(Team, TeamAdmin)
# admin.site.register(Service, ServiceAdmin)
# admin.site.register(Venue, VenueAdmin)
# admin.site.register(Photographer)
# admin.site.register(Caterer)
admin.site.register(Contact, ContactAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Image, ImageAdmin)
# admin.site.register(Decorator, DecoratorAdmin)
# admin.site.register(Makeup, MakeupAdmin)
# admin.site.register(WeddingPlanner, WeddingPlannerAdmin)
# admin.site.register(Mehndi, MehndiAdmin)
# admin.site.register(Pandit, PanditAdmin)
# admin.site.register(DJ, DJAdmin)
# admin.site.register(Transport, TransportAdmin)

