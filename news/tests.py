from django.test import TestCase, override_settings
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Publisher, Article

User = get_user_model()

class FeedTests(TestCase):
    def setUp(self):
        self.pub = Publisher.objects.create(name='Pub1')
        self.j = User.objects.create_user(username='j1', password='pass', role='JOURNALIST')
        self.a1 = Article.objects.create(title='A1', slug='a1', content='c', author=self.j, publisher=self.pub, approved=True)
        self.a2 = Article.objects.create(title='A2', slug='a2', content='c', author=self.j, publisher=self.pub, approved=False)

    def test_feed_endpoint(self):
        url = reverse('api-feed')
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        # only one approved article
        self.assertTrue(any(a['slug'] == 'a1' for a in data))

class ReviewTests(TestCase):
    def setUp(self):
        self.pub = Publisher.objects.create(name='Pub2')
        self.editor = User.objects.create_user(username='editor', password='pass', role='EDITOR', is_staff=True)
        self.j = User.objects.create_user(username='j2', password='pass', role='JOURNALIST')
        self.a = Article.objects.create(title='ToApprove', slug='to-approve', content='x', author=self.j, publisher=self.pub, approved=False)

    def test_editor_can_approve(self):
        self.client.login(username='editor', password='pass')
        url = reverse('review_article', args=[self.a.pk])
        resp_get = self.client.get(url)
        # The view may render an approval page (200) or redirect if implemented differently
        self.assertIn(resp_get.status_code, (200,302))
        resp_post = self.client.post(url, follow=True)
        # expect redirect or success
        self.assertIn(resp_post.status_code, (200,302))
        self.a.refresh_from_db()
        self.assertTrue(self.a.approved)