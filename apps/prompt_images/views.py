from rest_framework import generics
from .models import PromptImage
from .serializers import PromptImageSerializer


class PromptImageListAPIView(generics.ListAPIView):
    queryset = PromptImage.objects.all()
    serializer_class = PromptImageSerializer