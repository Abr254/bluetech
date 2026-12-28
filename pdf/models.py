
from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    media = models.ManyToManyField(
        'Media',
        blank=True,
        related_name='posts'
    )

    code_sample = models.ForeignKey(
        'CodeSample',
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    def __str__(self):
        return f"Post by {self.user.username} at {self.created_at}"


class Media(models.Model):
    IMAGE = 'image'
    VIDEO = 'video'

    MEDIA_TYPES = [
        (IMAGE, 'Image'),
        (VIDEO, 'Video'),
    ]

    # Legacy CloudinaryField is retained so existing records remain readable.
    file = CloudinaryField('file', resource_type='auto', blank=True, null=True)
    file_url = models.URLField(max_length=2048, blank=True)
    cloud_name = models.CharField(max_length=100, blank=True)
    public_id = models.CharField(max_length=255, blank=True)
    resource_type = models.CharField(max_length=20, blank=True)

    media_type = models.CharField(
        max_length=5,
        choices=MEDIA_TYPES
    )

    @property
    def display_url(self):
        if self.file_url:
            return self.file_url
        try:
            return self.file.url if self.file else ""
        except (AttributeError, ValueError):
            return ""

    def __str__(self):
        return f"{self.media_type} file"


class CodeSample(models.Model):
    code = models.TextField()
    language = models.CharField(max_length=100)

    def __str__(self):
        return f"Code Sample ({self.language})"
