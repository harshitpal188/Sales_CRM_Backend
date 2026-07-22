from django.db import models
from django.conf import settings

Category_choices=(
    ('','-None'),
    ('industrial automation','INDUSTRIAL AUTOMATION'),
    ('ai / ml digital transformation','AI / ML DIGITAL TRANSFORMATION'),
    ('data center','DATA CENTER'),
    ('telecome solution p 5g','TELECOME SOLUTION P 5G'),
    ('cyber security','CYBER SECURITY'),
    ('custom application development','CUSTOM APPLICATION DEVELOPMENT')
)

class Product(models.Model):
    Product_name=models.CharField(max_length=255)
    Product_Code=models.CharField(max_length=100,blank=True)
    Unit_price=models.DecimalField(max_digits=10,decimal_places=2)
    Description=models.TextField(blank=True)
    Product_category=models.CharField(max_length=100,choices=Category_choices,default='',blank=True)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['-created_at']

    def __str__(self):
        return self.Productname
