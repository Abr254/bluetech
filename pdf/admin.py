from django import forms
from django.contrib import admin
from .models import Post, Media, CodeSample
from Startech.cloudinary_failover import upload_media


class PostAdmin(admin.ModelAdmin):
    list_display = ('user', 'content', 'created_at')
    search_fields = ('content', 'user__username')
    ordering = ('-created_at',)


class MediaAdminForm(forms.ModelForm):
    upload = forms.FileField(required=False)

    class Meta:
        model = Media
        fields = ('media_type', 'upload')


class MediaAdmin(admin.ModelAdmin):
    form = MediaAdminForm
    list_display = ('media_type', 'cloud_name', 'public_id')
    list_filter = ('media_type',)
    search_fields = ('public_id', 'cloud_name')

    def save_model(self, request, obj, form, change):
        uploaded = form.cleaned_data.get('upload')
        if uploaded:
            resource_type = 'video' if obj.media_type == Media.VIDEO else 'image'
            result = upload_media(uploaded, resource_type=resource_type, folder='posts/media')
            obj.file_url = result['secure_url']
            obj.cloud_name = result['cloud_name']
            obj.public_id = result['public_id']
            obj.resource_type = result.get('resource_type', resource_type)
        super().save_model(request, obj, form, change)


class CodeSampleAdmin(admin.ModelAdmin):
    list_display = ('language', 'code')
    list_filter = ('language',)
    search_fields = ('code',)


admin.site.register(Post, PostAdmin)
admin.site.register(Media, MediaAdmin)
admin.site.register(CodeSample, CodeSampleAdmin)
