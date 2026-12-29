from django.urls import path, include

# from .api import PingAPIView


app_name = 'habits_api'

urlpatterns = [
    # path('ping/', PingAPIView.as_view(), name='ping'),
    path('habbits/', include('habits.api.urls')),
]
