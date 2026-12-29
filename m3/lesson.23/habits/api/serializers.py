from rest_framework import serializers

from habits.models import Habit


class HabitSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Habit
        fields = [
            'id',
            'user',
            'action',
            'time',
            'place',
            'is_public',
            'related_habit',
            'reward',
            'perdiocity',
            'is_pleasant',
            'duration',
            'created_at',
            'updated_at',
        ]

        read_only_fields = ['id', 'user', 'created_at', 'updated_at']