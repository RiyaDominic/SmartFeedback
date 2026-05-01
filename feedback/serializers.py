from rest_framework import serializers
from .models import Feedback

class FeedbackSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Feedback
        fields = ['id', 'user', 'user_name', 'user_email', 'message', 'sentiment', 'timestamp']
        read_only_fields = ['id', 'sentiment', 'timestamp']
