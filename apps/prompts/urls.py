from django.urls import path
from .views import PromptListAPIView, PromptDetailAPIView

urlpatterns = [
    path("", PromptListAPIView.as_view()),
    path("<slug:slug>/", PromptDetailAPIView.as_view()),
]