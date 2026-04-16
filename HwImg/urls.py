
from django.urls import path
from .views import img_position

urlpatterns = [
    path('', img_position, name='img_position'),
]
