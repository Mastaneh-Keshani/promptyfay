from rest_framework import serializers
from .models import Prompt
from apps.prompt_images.models import PromptImage

class PromptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prompt
        fields = "__all__"

