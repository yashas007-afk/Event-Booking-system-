from django.contrib import admin
from .models import Event, Booking
from django.urls import reverse
from django.utils.html import format_html
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'time', 'venue', 'available_seats', 'view_bookings')

    def view_bookings(self, obj):
        url = reverse('event_bookings', args=[obj.id])
        return format_html(f'<a href="{url}">View Bookings</a>')

    view_bookings.short_description = 'Bookings'

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('event', 'name', 'email', 'mobile_number', 'seats', 'booking_date')