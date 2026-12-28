from django.db import models
from .storage import CloudinaryStorage


class Document(models.Model):
    file = models.FileField(upload_to='documents/', storage=CloudinaryStorage)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    cloud_name = models.CharField(max_length=100, blank=True)
    public_id = models.CharField(max_length=255, blank=True)
    resource_type = models.CharField(max_length=20, blank=True, default='raw')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or self.file.name
