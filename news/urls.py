from django.urls import path, include
from . import views, api_views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'articles', api_views.ArticleViewSet, basename='article')
router.register(r'publishers', api_views.PublisherViewSet, basename='publisher')

urlpatterns = [
    path('articles/<int:pk>/approve/', views.approve_article, name='approve_article'),

    path('', views.index, name='index'),

    # Article CRUD
    path('articles/', views.ArticleListView.as_view(), name='article_list'),
    path('articles/<int:pk>/', views.ArticleDetailView.as_view(), name='article_detail'),
    path('articles/create/', views.ArticleCreateView.as_view(), name='article_create'),
    path('articles/<int:pk>/update/', views.ArticleUpdateView.as_view(), name='article_update'),
    path('articles/<int:pk>/delete/', views.ArticleDeleteView.as_view(), name='article_delete'),

    # Newsletter CRUD
    path('newsletters/', views.NewsletterListView.as_view(), name='newsletter_list'),
    path('newsletters/<int:pk>/', views.NewsletterDetailView.as_view(), name='newsletter_detail'),
    path('newsletters/create/', views.NewsletterCreateView.as_view(), name='newsletter_create'),
    path('newsletters/<int:pk>/update/', views.NewsletterUpdateView.as_view(), name='newsletter_update'),
    path('newsletters/<int:pk>/delete/', views.NewsletterDeleteView.as_view(), name='newsletter_delete'),

    # Publishers
    path('publishers/', views.PublisherListView.as_view(), name='publisher_list'),

    path('signup/', views.signup, name='signup'),
    path('', views.home, name='home'),
    path('publisher/<int:pk>/', views.publisher_detail, name='publisher_detail'),
    path('review/<int:pk>/', views.review_article, name='review_article'),
    path('api/', include(router.urls)),
    path('api/feed/', api_views.FeedAPIView.as_view(), name='api-feed'),
]


# Compatibility URL names expected by legacy templates
# These map template-friendly names (add_news, view_news, edit_news, categories, search_news)
# to existing class-based views so {% url 'add_news' %} etc. resolve.
urlpatterns += [
    path('add/', views.ArticleCreateView.as_view(), name='add_news'),
    path('view/', views.ArticleListView.as_view(), name='view_news'),
    path('edit/', views.ArticleListView.as_view(), name='edit_news'),
    path('categories/', views.PublisherListView.as_view(), name='categories'),
    path('search/', views.ArticleListView.as_view(), name='search_news'),
]
