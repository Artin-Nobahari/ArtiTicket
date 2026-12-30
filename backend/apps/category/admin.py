from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html


from .models import Category


# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "cover_preview",
        "title",
        "short_description",
        "sub_category",
        "is_active",
        "updated_at",
        "created_at",
    )

    list_filter = (
        "sub_category",
        "is_active",
        "updated_at",
        "created_at",
    )

    list_editable = (
        "title",
        "sub_category",
        "is_active",
    )

    search_fields = (
        "title",
        "slug",
        "description",
    )

    autocomplete_fields = ("sub_category",)

    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )

    exclude = ("slug",)

    fieldsets = (
        (
            _("General information"),
            {
                "fields": (
                    "title",
                    "description",
                    "sub_category",
                    "cover",
                )
            },
        ),
        (_("Status"), {"fields": ("is_active",)}),
        (
            _("Timestamps"),
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )

    @admin.display(description=_("Short description"))
    def short_description(self, obj):
        if obj.description:
            return obj.description[:150] + "..."
        else:
            return "-"

    @admin.display(description=_("cover"))
    def cover_preview(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:5px;" />',
                obj.image.url,
            )
        else:
            return "-"
