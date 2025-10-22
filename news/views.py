from django.utils import timezone
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test, permission_required
from django.contrib.auth import login, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponseForbidden
from .models import Publisher, Article, Newsletter
from .forms import CustomUserCreationForm


# ✅ SINGLE, FIXED JournalistRequiredMixin
class JournalistRequiredMixin(UserPassesTestMixin):
    """
    Allows access if the user is:
    - authenticated AND
    - in the 'Journalist' group OR
    - has the 'news.add_article' permission OR
    - is a superuser
    """

    def test_func(self):
        user = getattr(self.request, 'user', None)
        if not user or not user.is_authenticated:
            return False
        if getattr(user, 'is_superuser', False):
            return True
        return (
            user.groups.filter(name='Journalist').exists()
            or user.has_perm('news.add_article')
        )

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            # redirect to login page
            from django.contrib.auth.mixins import AccessMixin
            return AccessMixin.handle_no_permission(self)
        return HttpResponseForbidden("You do not have permission to access this page.")


# ✅ Home page
def home(request):
    publishers = Publisher.objects.all()[:6]
    articles = Article.objects.all().order_by('-created_at')[:6]
    return render(request, 'news/home.html', {'publishers': publishers, 'articles': articles})


# ✅ Publisher detail
def publisher_detail(request, pk):
    pub = get_object_or_404(Publisher, pk=pk)
    articles = pub.articles.all().order_by('-created_at')
    return render(request, 'news/publisher_detail.html', {'publisher': pub, 'articles': articles})


# ✅ Review article (editors / reviewers)
@login_required
@permission_required('news.change_article', raise_exception=True)
def review_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        # Future approve logic can go here
        return redirect('home')
    return render(request, 'news/review_article.html', {'article': article})


# ✅ Signup view
def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


# ✅ Article CRUD
class ArticleListView(ListView):
    model = Article
    template_name = "articles/article_list.html"


class ArticleDetailView(DetailView):
    model = Article
    template_name = "articles/article_detail.html"


class ArticleCreateView(LoginRequiredMixin, JournalistRequiredMixin, CreateView):
    model = Article
    fields = ['title', 'content', 'publisher']
    template_name = "articles/article_form.html"
    success_url = reverse_lazy('article_list')


class ArticleUpdateView(LoginRequiredMixin, JournalistRequiredMixin, UpdateView):
    model = Article
    fields = ['title', 'content', 'publisher']
    template_name = "articles/article_form.html"
    success_url = reverse_lazy('article_list')


class ArticleDeleteView(LoginRequiredMixin, JournalistRequiredMixin, DeleteView):
    model = Article
    template_name = "articles/article_confirm_delete.html"
    success_url = reverse_lazy('article_list')


# ✅ Newsletter CRUD
class NewsletterListView(ListView):
    model = Newsletter
    template_name = "newsletters/newsletter_list.html"


class NewsletterDetailView(DetailView):
    model = Newsletter
    template_name = "newsletters/newsletter_detail.html"


class NewsletterCreateView(LoginRequiredMixin, JournalistRequiredMixin, CreateView):
    model = Newsletter
    fields = ['title', 'content']
    template_name = "newsletters/newsletter_form.html"
    success_url = reverse_lazy('newsletter_list')


class NewsletterUpdateView(LoginRequiredMixin, JournalistRequiredMixin, UpdateView):
    model = Newsletter
    fields = ['title', 'content']
    template_name = "newsletters/newsletter_form.html"
    success_url = reverse_lazy('newsletter_list')


class NewsletterDeleteView(LoginRequiredMixin, JournalistRequiredMixin, DeleteView):
    model = Newsletter
    template_name = "newsletters/newsletter_confirm_delete.html"
    success_url = reverse_lazy('newsletter_list')


# ✅ Publisher list
class PublisherListView(ListView):
    model = Publisher
    template_name = "publishers/publisher_list.html"


# ✅ Index page
def index(request):
    return render(request, 'news/index.html', {'user': request.user})


# ✅ Approve article (for editors)
@login_required
@user_passes_test(lambda u: u.groups.filter(name='Editor').exists())
def approve_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if not article.approved:
        article.approved = True
        article.approved_at = timezone.now()
        article.approved_by = request.user
        article.save()
    return redirect('news:article_detail', pk=pk)
