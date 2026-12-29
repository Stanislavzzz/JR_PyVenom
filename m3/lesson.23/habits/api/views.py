from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated, AllowAny
from rest_framework import mixins  #, permissions
from rest_framework.generics import GenericAPIView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import viewsets

from .serializers import HabitSerializer
from habits.models import Habit


# class HabitListCreateView(APIView):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#
#     def get(self, request):
#         if request.user.is_authenticated:
#             queryset = Habit.objects.filter(user=request.user).order_by('-created_at')
#         else:
#             queryset = Habit.objects.filter(is_public=True).order_by('-created_at')
#
#         serializer = HabitSerializer(queryset, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def post(self, request):
#         serializer = HabitSerializer(data=request.data)
#
#         if not request.user.is_authenticated:
#             return Response(
#                 {"detail": "Authentication credentials were not provided."}, status=status.HTTP_401_UNAUTHORIZED)
#
#         if serializer.is_valid():
#             habbit =  serializer.save(user=request.user)
#             return Response(HabitSerializer(habbit).data, status=status.HTTP_201_CREATED)
#
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ===================================================================


# class HabitListCreateAPIView(
#     mixins.ListModelMixin,
#     mixins.CreateModelMixin,
#     GenericAPIView,
# ):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = HabitSerializer
#     queryset = Habit.objects.all()
#
#     def get_queryset(self):
#         """Возвращает queryset всех привычек текущего пользователя."""
#         base_qs = super().get_queryset()
#         # return base_qs.filter(user=self.request.user)
#
#         if self.request.user.is_authenticated:
#             return base_qs.filter(user=self.request.user)
#
#         return base_qs.filter(is_public=True)
#
#     def perform_create(self, serializer):
#         serializer.save(user=self.request.user)
#
#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)
#
#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)
#
#
# class HabitRetrieveUpdateDestroyAPIView(
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin,
#     GenericAPIView,
# ):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = HabitSerializer
#     queryset = Habit.objects.all()
#
#     def get_queryset(self):
#         base_qs = super().get_queryset()
#         return base_qs.filter(user=self.request.user)
#
#     def get(self, request, *args, **kwargs):
#         """Возвращает данные о привычке."""
#         return self.retrieve(request, *args, **kwargs)
#
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
#
#     def patch(self, request, *args, **kwargs):
#         return self.partial_update(request, *args, **kwargs)
#
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)


# ===============================================

# ===============================================

class HabitListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = HabitSerializer
    queryset = Habit.objects.all()

    def get_queryset(self):
        """Возвращает queryset всех привычек текущего пользователя."""
        base_qs = super().get_queryset()

        if self.request.user.is_authenticated:
            return base_qs.filter(user=self.request.user)

        return base_qs.filter(is_public=True)


class HabitRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = HabitSerializer
    queryset = Habit.objects.all()

    def get_queryset(self):
        base_qs = super().get_queryset()
        return base_qs.filter(user=self.request.user)


class HabitViewSet(viewsets.ModelViewSet):
    """Готовый набор представлений для работы с привычками.
        - list() GET /habits/
        - retrieve() GET /habits/<int:pk>
        - create() POST /habits/
        - update() PUT /habits/<int:pk>
        - partial_update() PATCH /habits/<int:pk>
        - destroy() DELETE /habits/<int:pk>
    """
    permission_classes = [IsAuthenticated]
    serializer_class = HabitSerializer
    queryset = Habit.objects.all()

    def get_queryset(self):
        base_qs = super().get_queryset()
        return base_qs.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)