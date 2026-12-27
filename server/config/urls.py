from django.contrib import admin
from django.urls import path
from django.urls import include

urlpatterns = [
    path('api/v1/admin/', admin.site.urls),
    path("api/v1/accounts/",include("apps.accounts.urls"))
]
