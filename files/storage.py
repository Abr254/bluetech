import os
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible

from Startech.cloudinary_failover import upload_media


@deconstructible
class CloudinaryStorage(Storage):
    """Django storage that stores the final Cloudinary URL in the FileField."""

    def _save(self, name, content):
        result = upload_media(content, resource_type="raw", folder="documents")
        return result["secure_url"]

    def _open(self, name, mode="rb"):
        raise NotImplementedError("Cloudinary files are accessed through their secure URL.")

    def url(self, name):
        if str(name).startswith(("https://", "http://")):
            return str(name)
        # Backward compatibility for older rows that stored a public ID.
        return f"https://res.cloudinary.com/{os.getenv('CLOUDINARY_PRIMARY_CLOUD_NAME', 'ddpphe1uv')}/raw/upload/{name}"

    def exists(self, name):
        # Uploads use generated Cloudinary public IDs; avoid a network request
        # during Django's collision checks.
        return False
