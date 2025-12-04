from django.db import models
from django.utils.translation import gettext_lazy as _


class LessonStatusTextChoice(models.TextChoices):
    NEW = "new", _("new")
    FINISHED = "finished", _("finished")
