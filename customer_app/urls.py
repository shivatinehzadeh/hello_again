from django.urls import path
from .views import AppUserView

urlpatterns = [
    path("users_info/", AppUserView.as_view(), name="appuser-list-create"),
]