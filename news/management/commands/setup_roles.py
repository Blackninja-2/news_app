from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from news.models import Article, Newsletter


class Command(BaseCommand):
    help = 'Create Reader, Editor, and Journalist groups with appropriate permissions.'

    def handle(self, *args, **options):
        # Create or get groups
        reader, _ = Group.objects.get_or_create(name='Reader')
        editor, _ = Group.objects.get_or_create(name='Editor')
        journalist, _ = Group.objects.get_or_create(name='Journalist')

        # Get content types
        article_ct = ContentType.objects.get_for_model(Article)
        newsletter_ct = ContentType.objects.get_for_model(Newsletter)

        def getperm(codename, ct):
            try:
                return Permission.objects.get(codename=codename, content_type=ct)
            except Permission.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Permission not found: {codename}"))
                return None

        perms = {
            'view_article': getperm('view_article', article_ct),
            'add_article': getperm('add_article', article_ct),
            'change_article': getperm('change_article', article_ct),
            'delete_article': getperm('delete_article', article_ct),
            'view_newsletter': getperm('view_newsletter', newsletter_ct),
            'add_newsletter': getperm('add_newsletter', newsletter_ct),
            'change_newsletter': getperm('change_newsletter', newsletter_ct),
            'delete_newsletter': getperm('delete_newsletter', newsletter_ct),
        }

        # Assign permissions safely
        reader.permissions.set([p for p in [
            perms['view_article'], perms['view_newsletter']
        ] if p])

        journalist.permissions.set([p for p in [
            perms['view_article'], perms['add_article'], perms['change_article'], perms['delete_article'],
            perms['view_newsletter'], perms['add_newsletter'], perms['change_newsletter'], perms['delete_newsletter']
        ] if p])

        editor.permissions.set([p for p in [
            perms['view_article'], perms['change_article'], perms['delete_article'],
            perms['view_newsletter'], perms['change_newsletter'], perms['delete_newsletter']
        ] if p])

        self.stdout.write(self.style.SUCCESS('✅ Groups and permissions created or updated successfully!'))
