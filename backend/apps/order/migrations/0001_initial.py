# Generated for the ArtiTicket order app.

import uuid

import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
from django.utils.translation import gettext_lazy as _


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("event", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Order",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_("created at"))),
                ("updated_at", models.DateTimeField(auto_now=True, editable=False, verbose_name=_("updated at"))),
                ("order_number", models.UUIDField(default=uuid.uuid4, editable=False, unique=True, verbose_name=_("order number"))),
                ("total_price", models.DecimalField(decimal_places=0, default=0, max_digits=9, verbose_name=_("total price"))),
                ("status", models.CharField(choices=[("pending", _("Pending")), ("paid", _("Paid")), ("cancelled", _("Cancelled")), ("expired", _("Expired")), ("refunded", _("Refunded"))], default="pending", max_length=20, verbose_name=_("status"))),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="orders", to=settings.AUTH_USER_MODEL, verbose_name=_("user"))),
            ],
            options={
                "verbose_name": _("order"),
                "verbose_name_plural": _("orders"),
                "ordering": ("-created_at",),
            },
        ),
        migrations.CreateModel(
            name="OrderItem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_("created at"))),
                ("updated_at", models.DateTimeField(auto_now=True, editable=False, verbose_name=_("updated at"))),
                ("quantity", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name=_("quantity"))),
                ("unit_price", models.PositiveBigIntegerField(verbose_name=_("unit price"))),
                ("order", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="items", to="order.order", verbose_name=_("order"))),
                ("ticket_type", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="order_items", to="event.tickettype", verbose_name=_("ticket type"))),
            ],
            options={
                "verbose_name": _("order item"),
                "verbose_name_plural": _("order items"),
            },
        ),
    ]
