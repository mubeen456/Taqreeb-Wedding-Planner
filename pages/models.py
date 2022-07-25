from email import message
from statistics import mode
from django.db import models
from datetime import datetime
from ckeditor.fields import RichTextField
from multiselectfield import MultiSelectField
from datetime import datetime

# Create your models here.

class Team (models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='photos/%y/%m/%d/')
    facebook_link = models.URLField(max_length=255)
    twitter_link = models.URLField(max_length=255)
    linkedin_link = models.URLField(max_length=255)
    is_featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name

############################################################################################

class Contact (models.Model):
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    phone = models.IntegerField()
    subject = models.CharField(max_length=255)
    message = models.TextField(max_length=500, blank=True)
    created_date = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.name

#############################################################################################

# class Service (models.Model):
#     service_name = models.CharField(max_length=255)
#     service_description = models.CharField(max_length=500)
#     service_icon_name = models.CharField(max_length=50)
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.service_name
##############################################################################################
# class Venue (models.Model):

#     state_choice = (
#         ('MP', 'Madhya Pradesh'),
#         ('UP', 'Utter Pradesh'),
#         ('KA', 'Karnataka'),
#         ('KL', 'Kerala'),
#         ('MH', 'Maharashtra'),
#     )

#     amenities_choices = (
#         ('Parking Area', 'Parking Area'),
#         ('Air Conditioning', 'Air Conditioning'),
#         ('CCTV', 'CCTV'),
#     )

#     venue_title = models.CharField(max_length=255)
#     state = models.CharField(choices=state_choice, max_length=100)
#     city = models.CharField(max_length=50)
#     featured_package_price = models.IntegerField()
#     guests = models.IntegerField()
#     amenities = MultiSelectField(choices=amenities_choices, max_length=100)
#     venue_photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     venue_photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     venue_photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     venue_photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     venue_photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     description = models.TextField(max_length=500, blank=True)
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.venue_title
        
################################################################################################
# class Photographer (models.Model):

#     services_choice = (
#         ('Wedding Photography', 'Wedding Photography'),
#         ('Portrait Photography', 'Portrait Photography'),
#         ('Event Photography', 'Event Photography'),
#     )

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     services = MultiSelectField(choices=services_choice, max_length=255)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     facebook_link = models.URLField(max_length=255)
#     twitter_link = models.URLField(max_length=255)
#     linkedin_link = models.URLField(max_length=255)
#     price = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title

################################################################################################

# class Caterer (models.Model):

#     menu_choice = (
#         ('North Indian', 'North Indian'),
#         ('South Indian', 'South Indian'),
#         ('Chinese', 'Chinese'),
#         ('Drinks ', 'Drinks'),
#         ('Thai', 'Thai'),
#     )

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     menu = MultiSelectField(choices=menu_choice, max_length=255)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     facebook_link = models.URLField(max_length=255)
#     twitter_link = models.URLField(max_length=255)
#     linkedin_link = models.URLField(max_length=255)
#     featured_package_price = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title

################################################################################################

class Review (models.Model):
    bride_name = models.CharField(max_length=50)
    groom_name = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='photos/%y/%m/%d/')
    description = models.TextField(max_length=1000)
    is_featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.bride_name

###############################################################################################


class Image (models.Model):
    title = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos/%y/%m/%d/')
    is_featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.title

#################################################################################################
# class Decorator (models.Model):

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     booked_for = models.DateTimeField (default = datetime.now, blank = True)
#     featured_package_price = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title


##################################################################################################


# class Makeup (models.Model):

#     type_choice = (
#         ('Bride', 'Bride'),
#         ('Groom', 'Groom'),
#         ('Family', 'Family'),
#     )

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     type = MultiSelectField(choices=type_choice, max_length=255)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     booked_for = models.DateTimeField (default = datetime.now, blank = True)
#     featured_package_price = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title


####################################################################################################

# class WeddingPlanner (models.Model):

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     booked_for = models.DateTimeField (default = datetime.now, blank = True)
#     featured_package_price = models.IntegerField()
#     events_completed = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title


####################################################################################################

# class Mehndi (models.Model):

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     booked_for = models.DateTimeField (default = datetime.now, blank = True)
#     featured_package_price = models.IntegerField()
#     events_completed = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title


####################################################################################################

# class Pandit (models.Model):

    # title = models.CharField(max_length=255)
    # description = models.TextField(max_length=500, blank=True)
    # photo = models.ImageField(upload_to='photos/%y/%m/%d/')
    # photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
    # photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
    # photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
    # photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
    # booked_for = models.DateTimeField (default = datetime.now, blank = True)
    # featured_package_price = models.IntegerField()
    # events_completed = models.IntegerField()
    # is_featured = models.BooleanField(default=False)
    # created_date = models.DateTimeField(default=datetime.now, blank=True)

    # def __str__(self):
    #     return self.title

####################################################################################################

# class DJ (models.Model):

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     booked_for = models.DateTimeField (default = datetime.now, blank = True)
#     featured_package_price = models.IntegerField()
#     events_completed = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title

#####################################################################################################

# class Transport (models.Model):

#     title = models.CharField(max_length=255)
#     description = models.TextField(max_length=500, blank=True)
#     photo = models.ImageField(upload_to='photos/%y/%m/%d/')
#     photo_1 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_2 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_3 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     photo_4 = models.ImageField(upload_to='photos/%y/%m/%d/', blank=True)
#     booked_for = models.DateTimeField (default = datetime.now, blank = True)
#     featured_package_price = models.IntegerField()
#     is_featured = models.BooleanField(default=False)
#     created_date = models.DateTimeField(default=datetime.now, blank=True)

#     def __str__(self):
#         return self.title

######################################################################################################