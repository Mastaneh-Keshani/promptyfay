from django.urls import path

from .views import (
    OrderCreateAPIView,
    OrderListAPIView,
)

urlpatterns = [
    path("", OrderListAPIView.as_view()),
    path("create/", OrderCreateAPIView.as_view()),
]