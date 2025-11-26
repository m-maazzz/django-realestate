from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from listings.models import Agent

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_agent_profile(sender, instance, created, **kwargs):
    if created and instance.is_agent:
        Agent.objects.create(
            user=instance,
            name=instance.get_full_name() or instance.username,
            email=instance.email,
        )
