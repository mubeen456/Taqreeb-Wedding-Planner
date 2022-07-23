from django.db import models
from pages.models import Venue
from pages.views import venues
from datetime import datetime
# Create your models here.

class Booking(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    phone = models.CharField(max_length = 12, unique = True)
    venue_id = models.IntegerField()
    user_id = models.IntegerField()
    guests = models.IntegerField(default=100)
    venue_title = models.CharField(max_length=255)
    event_date = models.DateTimeField(default=datetime.now, blank=True)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    amount = models.IntegerField()
    created_date = models.DateTimeField()

    def __str__(self):
        return self.first_name