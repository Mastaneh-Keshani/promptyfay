from rest_framework import serializers
from .models import PromptImage


class PromptImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PromptImage
        fields = "__all__"