
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from django.core.mail import send_mail
from .models import Article
import requests
from django.db import transaction

@receiver(post_save, sender=Article)
def article_approved_signal(sender, instance: Article, created, **kwargs):
    """Send emails and post to X when an article is approved.
       This handler is idempotent: it will only act when instance.approved is True and instance.notified is False.
       After successful notifications it will mark instance.notified = True (atomic update).
    """
    try:
        if not instance.approved:
            return
        # Only notify once
        if instance.notified:
            return

        recipients = set()

        # publisher subscribers
        if instance.publisher:
            for user in instance.publisher.subscribed_readers.all():
                if user.email:
                    recipients.add(user.email)

        # journalist subscribers (subscribers to the author)
        for user in instance.author.journalist_subscribers.all():
            if user.email:
                recipients.add(user.email)

        recipients = [r for r in recipients if r]

        # Send emails (development: console backend will print)
        if recipients:
            subject = f'New article published: {instance.title}'
            message = instance.excerpt or (instance.content[:500] + '...')
            from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', 'webmaster@localhost')
            for r in recipients:
                try:
                    send_mail(subject, message, from_email, [r], fail_silently=False)
                except Exception as e:
                    # Log and continue
                    print('Email send error for', r, ':', e)

        # Post to X/Twitter using bearer token (text-only). If no token, print for dev.
        bearer = getattr(settings, 'X_API_BEARER_TOKEN', None)
        tweet_text = f"{instance.title} — by {instance.author.username}\n{instance.excerpt or instance.content[:200]}"
        if bearer:
            url = 'https://api.twitter.com/2/tweets'
            headers = {'Authorization': f'Bearer {bearer}', 'Content-Type': 'application/json'}
            payload = {'text': tweet_text}
            try:
                resp = requests.post(url, headers=headers, json=payload, timeout=10)
                if resp.status_code not in (200, 201):
                    print('X post failed', resp.status_code, resp.text)
            except Exception as e:
                print('X post exception', e)
        else:
            print('[DEV MODE] X post skipped. Tweet would be:', tweet_text)

        # Mark notified True atomically to avoid race conditions and re-notifying.
        Article.objects.filter(pk=instance.pk, notified=False).update(notified=True)
    except Exception as e:
        # ensure the signal doesn't crash the request/transaction
        print('article_approved_signal exception:', e)
