from django.urls import path

from . import views

app_name = "cart"

urlpatterns = [
    path("", views.carts, name="carts"),
    path("add/<int:id>/", views.add, name="add"),
    path("remove/<int:id>/", views.remove, name="remove"),
    path("update/<int:id>/", views.update, name="update"),
    path("clear/", views.clear, name="clear"),
]
