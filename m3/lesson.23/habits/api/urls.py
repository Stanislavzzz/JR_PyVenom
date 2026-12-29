from django.urls import path, include
from rest_framework.routers import DefaultRouter
# from .views import HabitListCreateView
from .views import HabitRetrieveUpdateDestroyAPIView, HabitListCreateAPIView, HabitViewSet


router = DefaultRouter()

router.register('', HabitViewSet, basename='habit')
app_name = 'habits_api'


urlpatterns = [
    path('', HabitListCreateAPIView.as_view(), name='list_create'),
    path('<int:pk>/', HabitRetrieveUpdateDestroyAPIView.as_view(), name='detail'),
]

urlpatterns += [path("", include(router.urls))]