from django.urls import path
from . import views

urlpatterns = [
    path('events/', views.event_list),
    path('events/<int:event_id>/', views.event_detail),
    path('events/<int:event_id>/register/', views.register_event),
    path('registrations/<int:user_id>/', views.my_registrations),
    path('registrations/cancel/<int:registration_id>/', views.cancel_registration),
]
