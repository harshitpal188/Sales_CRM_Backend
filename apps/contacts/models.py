from django.db import models
from django.conf import settings

# Create your models here.
class Contact(models.Model):
    first_name=models.CharField(max_length=50)
    last_name=models.CharField(max_length=50,blank=True)
    title=models.CharField(max_length=100,blank=True)
    email=models.EmailField(blank=True)
    company=models.ForeignKey(
        'companies.Company',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="contacts",
    )
    mobile=models.CharField(max_length=50,blank=True)
    description=models.TextField(blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='contacts',
    )
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['-created_at']

    def __str__(self):
        return f'{self.first_name} {self.last_name}'.strip()