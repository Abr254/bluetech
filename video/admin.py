
from django import forms
from django.contrib import admin
from .models import Video
from Startech.cloudinary_failover import upload_media


class VideoAdminForm(forms.ModelForm):
    upload = forms.FileField(
        required=False,
        help_text="Choose a video to upload to Cloudinary."
    )

    class Meta:
        model = Video
        fields = ("title", "upload")


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    form = VideoAdminForm

    list_display = (
        "title",
        "cloud_name",
        "public_id",
        "resource_type",
    )

    search_fields = ("title", "public_id", "cloud_name")

    def save_model(self, request, obj, form, change):
        uploaded = form.cleaned_data.get("upload")

        if uploaded:
            result = upload_media(
                uploaded,
                resource_type="video",
                folder="tutorials/videos"
            )

            obj.video_url = result["secure_url"]
            obj.cloud_name = result["cloud_name"]
            obj.public_id = result["public_id"]
            obj.resource_type = result.get(
                "resource_type",
                "video"
            )

        super().save_model(request, obj, form, change)
