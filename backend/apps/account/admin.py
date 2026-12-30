from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            _("Additional information"),
            {"fields": ("phone_number",)},
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            _("Additional information"),
            {"fields": ("phone_number",)},
        ),
    )

    list_display = (
        "id",
        "username",
        "email",
        "phone_number",
        "is_staff",
        "is_active",
        "date_joined",
    )

    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "phone_number",
    )

    ordering = ("-date_joined",)
    readonly_fields = ("last_login", "date_joined")
