from apps.event.models import TicketType


class Cart:
    """
    Session-based shopping cart.
    """

    SESSION_KEY = "cart"

    def __init__(self, request):
        self.session = request.session

        self.cart = self.session.get(self.SESSION_KEY, {})

    def add(self, id, quantity=1, override=False):
        id = str(id)

        if id not in self.cart:
            self.cart[id] = {
                "quantity": 0,
            }

        if override:
            self.cart[id]["quantity"] = quantity
        else:
            self.cart[id]["quantity"] += quantity

        self.save()

    def remove(self, id):
        id = str(id)

        if self.cart[id]['quantity'] > 1:
            del self.cart[id]
            self.save()

    def save(self):
        self.session[self.SESSION_KEY] = self.cart
        self.session.modified = True

    def clear(self):
        self.session.pop(self.SESSION_KEY, None)
        self.session.modified = True

    def __iter__(self):
        ticket_ids = self.cart.keys()

        tickets = TicketType.objects.filter(
            id__in=ticket_ids,
            is_active=True,
        ).select_related(
            "session",
            "session__event",
        )

        for ticket in tickets:
            item = self.cart[str(ticket.id)].copy()

            item["ticket"] = ticket
            item["price"] = ticket.discounted_price
            item["total_price"] = (
                ticket.discounted_price * item["quantity"]
            )

            yield item

    def __len__(self):
        return sum(
            item["quantity"]
            for item in self.cart.values()
        )

    def get_total_price(self):
        return sum(
            item["total_price"]
            for item in self
        )
