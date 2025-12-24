from django.urls import path
from . import views

urlpatterns = [
    path(
        "v1/phone_number/",
        views.PhoneNumberView.as_view(),
        name="phone_number",
    ),
]