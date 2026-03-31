from django.db import models

class Banner(models.Model):
    image=models.ImageField(upload_to='banners/')
    discount=models.CharField(max_length=100)
    title=models.CharField(max_length=100)
    info=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    