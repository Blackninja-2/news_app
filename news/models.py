from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.utils.text import slugify

ROLE_CHOICES = (
    ('reader', 'Reader'),
    ('editor', 'Editor'),
    ('journalist', 'Journalist'),
)

class Publisher(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class CustomUser(AbstractUser):
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='reader')
    subscriptions_publishers = models.ManyToManyField(Publisher, blank=True, related_name='subscribed_users')
    subscriptions_journalists = models.ManyToManyField('self', blank=True, symmetrical=False, related_name='subscribed_followers')

    def save(self, *args, **kwargs):
        # When switching role, enforce invariants: readers may subscribe; journalists should not have subscriptions.
        super().save(*args, **kwargs)
        if self.role == 'journalist':
            # clear reader-style subscriptions
            self.subscriptions_publishers.clear()
            self.subscriptions_journalists.clear()

    def __str__(self):
        return self.username

class Article(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, blank=True)
    excerpt = models.TextField(blank=True)
    content = models.TextField()
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, related_name='articles')
    author = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, related_name='articles')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    approved = models.BooleanField(default=False)
    approved_at = models.DateTimeField(null=True, blank=True)
    approved_by = models.ForeignKey(CustomUser, null=True, blank=True, on_delete=models.SET_NULL, related_name='approved_articles')

    # internal flag to prevent duplicate notifications from signals
    notified = models.BooleanField(default=False)

    class Meta:
        unique_together = ('slug', 'publisher')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:200]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Newsletter(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='newsletters')
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, related_name='newsletters', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    approved = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title
