from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Payment

@receiver(post_save, sender=Payment)
def update_claim_status(sender, instance, created, **kwargs):
    if created:
        instance.claim.status = 'approved'
        instance.claim.save()
