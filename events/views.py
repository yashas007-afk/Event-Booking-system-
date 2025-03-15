from django.shortcuts import render, get_object_or_404, redirect
from .models import Event, Booking
from .forms import BookingForm
from django.core.mail import send_mail

# List all events
def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/event_list.html', {'events': events})

# Event details and booking
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.event = event
            if event.available_seats >= booking.seats:
                event.available_seats -= booking.seats
                event.save()
                booking.save()
                send_mail(
                    'Booking Confirmation',
                    f"Thank you for booking {booking.seats} seat(s) for {event.title}.",
                    'from@example.com',
                    [booking.email],
                )
                return redirect('event_list')
            else:
                form.add_error(None, 'Not enough seats available!')
    else:
        form = BookingForm()
    return render(request, 'events/event_detail.html', {'event': event, 'form': form})

def event_bookings(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    bookings = Booking.objects.filter(event=event)
    return render(request, 'events/event_bookings.html', {'event': event, 'bookings': bookings})
    
