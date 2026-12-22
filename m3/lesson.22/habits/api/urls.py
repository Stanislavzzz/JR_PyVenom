from django.urls import path
from .views import HabitListCreateView


app_name = 'habits_api'


urlpatterns = [
    path('', HabitListCreateView.as_view(), name='list_create'),
]