from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer

# View all events
@api_view(['GET'])
def event_list(request):
    events = Event.objects.all()
    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)

# View details of one event
@api_view(['GET'])
def event_detail(request, event_id):
    try:
        event = Event.objects.get(id=event_id)
        serializer = EventSerializer(event)
        return Response(serializer.data)
    except Event.DoesNotExist:
        return Response({'error': 'Event not found'}, status=status.HTTP_404_NOT_FOUND)

# Register user for event
@api_view(['POST'])
def register_event(request, event_id):
    user_id = request.data.get('user_id')
    try:
        event = Event.objects.get(id=event_id)
        if event.available_seats <= 0:
            return Response({'error': 'No seats available'}, status=status.HTTP_400_BAD_REQUEST)
        Registration.objects.create(user_id=user_id, event=event)
        event.available_seats -= 1
        event.save()
        return Response({'message': 'Registered successfully!'})
    except Event.DoesNotExist:
        return Response({'error': 'Event not found'}, status=status.HTTP_404_NOT_FOUND)

# View user's registrations
@api_view(['GET'])
def my_registrations(request, user_id):
    registrations = Registration.objects.filter(user_id=user_id)
    serializer = RegistrationSerializer(registrations, many=True)
    return Response(serializer.data)

# Cancel a registration
@api_view(['DELETE'])
def cancel_registration(request, registration_id):
    try:
        reg = Registration.objects.get(id=registration_id)
        event = reg.event
        event.available_seats += 1
        event.save()
        reg.delete()
        return Response({'message': 'Registration cancelled successfully!'})
    except Registration.DoesNotExist:
        return Response({'error': 'Registration not found'}, status=status.HTTP_404_NOT_FOUND)
