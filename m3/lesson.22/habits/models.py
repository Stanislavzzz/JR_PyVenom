from django.db import models
from django.conf import settings


class Habit(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='habits',
        verbose_name='Пользователь',
    )

    related_habit = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        related_name='reward_for',
        verbose_name='Связанная приятная привычка',
        blank=True,
        null=True,
        help_text='Укажите приятную привычку'
    )

    place = models.CharField(
        max_length=255,
        verbose_name='Место',
        help_text='Укажите место, где можно выполнять привычку'
    )
    time = models.TimeField(
        verbose_name='Время выполнения',
        help_text='Укажите время, во сколько можно выполнять привычку (21:00)'
    )
    action = models.CharField(
        max_length=255,
        verbose_name='Действие',
        help_text='Укажите действие, которое можно выполнить (нпример, гулять 20 минут)'
    )

    is_pleasant = models.BooleanField(
        default=False,
        verbose_name='Приятная привычка?',
        help_text='Отметьте, если это привычка-вознаграждение'
    )

    perdiocity = models.PositiveSmallIntegerField(
        default=1,
        verbose_name='Периодичность (дни)',
        help_text='Укажите периодичность выполнения привычки (в днях)'
    )

    reward = models.CharField(
        max_length=255,
        verbose_name='Вознаграждение',
        help_text='Укажите вознаграждение, которое можно получить за выполнение привычки',
        null=True,
        blank=True
    )

    duration = models.PositiveSmallIntegerField(
        default=60,
        verbose_name='Длительность (секунд)',
        help_text='Укажите длительность выполнения привычки (в секундах)'
    )

    is_public = models.BooleanField(
        default=False,
        verbose_name='Публичная привычка?',
        help_text='Публичная привычка доступна всем пользователям'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
        help_text='Дата создания привычки'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата последнего обновления',
        help_text='Дата последнего обновления привычки'
    )

    def __str__(self):
        return f'[{self.user}]  {self.action} @ {self.time}'

    class Meta:
        verbose_name = 'Привычка'
        verbose_name_plural = 'Привычки'
        ordering = ['-created_at']