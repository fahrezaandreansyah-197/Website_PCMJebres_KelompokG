from django.urls import path
from .views import AgendaAPIView

urlpatterns = [
    path('agenda/', AgendaAPIView.as_view(), name='api-agenda'),
]
