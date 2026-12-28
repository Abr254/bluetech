from django.contrib import admin
from django import forms
from .models import Document
from Startech.cloudinary_failover import upload_media


class DocumentAdminForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ('file', 'title', 'description')


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    form = DocumentAdminForm
    list_display = ('title', 'cloud_name', 'uploaded_at')
    search_fields = ('title', 'description', 'public_id')

    def save_model(self, request, obj, form, change):
        uploaded = form.cleaned_data.get('file')
        if uploaded and not str(getattr(uploaded, 'name', '')).startswith(('http://', 'https://')):
            result = upload_media(uploaded, resource_type='raw', folder='documents')
            obj.file = result['secure_url']
            obj.cloud_name = result['cloud_name']
            obj.public_id = result['public_id']
            obj.resource_type = result.get('resource_type', 'raw')
        super().save_model(request, obj, form, change)
