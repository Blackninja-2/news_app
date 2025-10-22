from rest_framework import serializers
from .models import Article, Publisher, Newsletter
from django.contrib.auth import get_user_model

User = get_user_model()

class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['id', 'name', 'description']

class ArticleSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    publisher = PublisherSerializer(read_only=True)
    class Meta:
        model = Article
        fields = ['id','title','slug','content','author','publisher','approved','approved_at']

class NewsletterSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    publisher = PublisherSerializer(read_only=True)
    class Meta:
        model = Newsletter
        fields = ['id','title','content','author','publisher','approved','created_at']