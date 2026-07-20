from django.conf import settings
from django.db import models

class Company(models.Model):
    name=models.CharField(max_length=255)
    phone=models.CharField(max_length=50,blank=True)
    website=models.URLField(blank=True)
    description=models.TextField(blank=True)
    owner=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="companies"
    )
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['-created_at']

    def __str__(self):
      return self.name