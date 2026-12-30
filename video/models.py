
from django.db import models
from cloudinary.models import CloudinaryField


class Video(models.Model):
    title = models.CharField(max_length=255)

    # Legacy Cloudinary field retained for existing uploads.
    video = CloudinaryField(
        'video',
        resource_type='video',
        blank=True,
        null=True
    )

    # Supports primary and secondary Cloudinary uploads.
    video_url = models.URLField(
        max_length=2048,
        blank=True
    )

    cloud_name = models.CharField(
        max_length=100,
        blank=True
    )

    public_id = models.CharField(
        max_length=255,
        blank=True
    )

    @property
    def display_url(self):
        if self.video_url:
            return self.video_url

        try:
            return self.video.url if self.video else ""
        except (AttributeError, ValueError):
            return ""

    def __str__(self):
        return self.title
