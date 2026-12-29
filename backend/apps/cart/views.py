from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.event.models import TicketType
from .cart import Cart


def carts(request):
    cart = Cart(request)
    return render(request, "cart/cart.html", {"cart": cart})


def _get_available_ticket(ticket_type_id):
    now = timezone.now()
    return get_object_or_404(
        TicketType.objects.select_related("session", "session__event"),
        pk=ticket_type_id,
        is_active=True,
        session__is_active=True,
        session__event__status="published",
        sale_start__lte=now,
        sale_end__gt=now,
    )


@require_POST
def add(request, id):
    ticket = _get_available_ticket(id)
    cart = Cart(request)

    try:
        quantity = int(request.POST.get("quantity", 1))
    except (TypeError, ValueError):
        quantity = 0

    current_quantity = cart.cart.get(str(ticket.pk), {}).get("quantity", 0)
    if quantity < 1:
        messages.error(request, "تعداد واردشده معتبر نیست.")
    elif current_quantity + quantity > ticket.remaining_capacity:
        messages.error(request, "تعداد بلیت درخواستی بیشتر از ظرفیت باقی‌مانده است.")
    else:
        cart.add(ticket.pk, quantity=quantity)
        messages.success(request, "بلیت به سبد خرید اضافه شد.")

    return redirect("cart:carts")


@require_POST
def remove(request, id):
    Cart(request).remove(id)
    messages.success(request, "بلیت از سبد خرید حذف شد.")
    return redirect("cart:carts")


@require_POST
def update(request, id):
    cart = Cart(request)
    ticket = _get_available_ticket(id)

    if str(ticket.pk) not in cart.cart:
        return redirect("cart:carts")

    try:
        quantity = int(request.POST.get("quantity", 0))
    except (TypeError, ValueError):
        quantity = 0

    if quantity <= 0:
        cart.remove(ticket.pk)
    elif quantity > ticket.remaining_capacity:
        messages.error(request, "تعداد واردشده بیشتر از ظرفیت باقی‌مانده است.")
    else:
        cart.add(ticket.pk, quantity=quantity, override_quantity=True)
        messages.success(request, "سبد خرید به‌روزرسانی شد.")

    return redirect("cart:carts")


@require_POST
def clear(request):
    Cart(request).clear()
    messages.success(request, "سبد خرید خالی شد.")
    return redirect("cart:carts")
