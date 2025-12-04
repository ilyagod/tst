from celery import shared_task
from django.apps import apps


@shared_task
def notify_lesson_created(lesson_id):
    Lesson = apps.get_model("lessons", "Lesson")

    try:
        lesson = Lesson.objects.select_related("user").get(pk=lesson_id)
    except Lesson.DoesNotExist:
        return

    print(f"Для пользователя {lesson.user.username} появился новый урок {lesson.name}")


@shared_task
def notify_lesson_status_change(lesson_id, old_status):
    Lesson = apps.get_model("lessons", "Lesson")
    try:
        lesson = Lesson.objects.select_related("user").get(pk=lesson_id)
    except Lesson.DoesNotExist:
        return

    print(
        f"Для урока {lesson.name} у пользователя {lesson.user.username}"
        f" изменился статус с {old_status} на {lesson.status}"
    )
