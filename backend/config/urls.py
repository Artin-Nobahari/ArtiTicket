"""
URL configuration for config project.
"""

from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.conf import settings

urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),
]

urlpatterns += i18n_patterns(
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("event/", include("apps.event.urls")),
    path("cart/", include("apps.cart.urls")),
    path("dashboard/", include("apps.dashboard.urls")),
    path("payment/", include("apps.payment.urls")),
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns.append(
        path("__reload__/", include("django_browser_reload.urls")),
    )
