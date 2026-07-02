from rest_framework import generics
from .models import Prompt
from .serializers import PromptSerializer
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class PromptListAPIView(generics.ListAPIView):
    queryset = Prompt.objects.filter(is_active=True)
    serializer_class = PromptSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category"]
    search_fields = ["title", "description"]
    ordering_fields = ["price", "created_at"]


class PromptDetailAPIView(generics.RetrieveAPIView):
    queryset = Prompt.objects.filter(is_active=True)
    serializer_class = PromptSerializer
    lookup_field = "slug"
