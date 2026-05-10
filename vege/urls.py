from django.urls import path
from .views import *

urlpatterns = [
    path('', receipes, name='receipes'),
    path('delete-receipe/<id>/', delete_receipe),
    path('update-receipe/<id>/', update_receipe),
]