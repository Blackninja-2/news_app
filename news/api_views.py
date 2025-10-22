from rest_framework import viewsets, permissions
from .models import Article, Publisher
from .serializers import ArticleSerializer, PublisherSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Article.objects.filter(approved=True).order_by('-approved_at')
    serializer_class = ArticleSerializer
    permission_classes = [permissions.AllowAny]

class PublisherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    permission_classes = [permissions.AllowAny]

class FeedAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        publishers = request.query_params.get('publishers')
        journalists = request.query_params.get('journalists')
        qs = Article.objects.filter(approved=True)
        if publishers:
            pks = [int(x) for x in publishers.split(',') if x.strip().isdigit()]
            qs = qs.filter(publisher__id__in=pks)
        if journalists:
            jks = [int(x) for x in journalists.split(',') if x.strip().isdigit()]
            qs = qs.filter(author__id__in=jks)
        serializer = ArticleSerializer(qs.distinct(), many=True)
        return Response(serializer.data)
