from django.db import models

from lessons.enums import LessonStatusTextChoice
from lessons.tasks import notify_lesson_created, notify_lesson_status_change
from school.mixins import CreatedAtMixin, UUIDPrimaryKeyMixin


class Lesson(UUIDPrimaryKeyMixin, CreatedAtMixin):
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=16, choices=LessonStatusTextChoice.choices, default=LessonStatusTextChoice.NEW)
    user = models.ForeignKey("users.User", related_name="lessons", on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        old_obj = None
        if self.created_at:
            old_obj = type(self).objects.get(pk=self.pk)

        super().save(*args, **kwargs)

        if old_obj and old_obj.status != self.status:
            notify_lesson_status_change.delay(self.pk, old_obj.status)
        elif not old_obj:
            notify_lesson_created.delay(self.pk)
