from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import BaseModel


# Create your models here.
class Category(BaseModel):
    """
    Event category model.
    """

    title = models.CharField(
        max_length=255,
        unique=True,
        verbose_name=_("title"),
    )

    description = models.TextField(
        blank=True,
        verbose_name=_("description"),
    )

    sub_category = models.ForeignKey(
        blank=True,
        to="self",
        on_delete=models.CASCADE,
        related_name="sub_categories",
        verbose_name=_("sub category"),
    )

    cover = models.ImageField(
        upload_to="categories/covers/",
        blank=True,
        verbose_name=_("cover"),
    )

    class Meta:
        verbose_name = _("category")
        verbose_name_plural = _("categories")
        ordering = ("title",)

    def __str__(self):
        return self.title
