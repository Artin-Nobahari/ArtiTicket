from django.urls import path

from .views import *

app_name = "cart"

urlpatterns = [
    path("", items, name="items"),
    path("add/<int:id>/", add, name="add"),
    path("remove/<int:id>/", remove, name="remove"),
    path("update/<int:id>/", update, name="update"),
    path("clear/", clear, name="clear"),
]
