from django.db import models
from django.utils.timezone import now

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=255)
    available_seats = models.PositiveIntegerField()

    def __str__(self):
        return self.title

class Booking(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    seats = models.PositiveIntegerField()
    mobile_number = models.CharField(max_length=15)
    booking_date = models.DateTimeField(default=now)

    def __str__(self):
        return f"{self.name} - {self.event.title}"