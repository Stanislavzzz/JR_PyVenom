from celery import shared_task
import time
from django.core.mail import send_mail

from .models import Post


@shared_task
def add_task(x, y):
    time.sleep(5)
    return x + y


@shared_task
def send_email_task(recipient_email, subject, message):
    """Фоновая задача для отправки электронной почты."""
    send_mail(
        subject=subject,
        message=message,
        from_email='admin@example.com',
        recipient_list=[recipient_email],
    )
    return f"Email был отправлен {recipient_email}"


@shared_task
def inc_post_rating():
    """Периодическое увеличение всех постов."""
    posts = Post.objects.all()
    for post in posts:
        post.rating += 1
        post.save()
    return f"Рейтинг {posts.count()} постов был увеличен"