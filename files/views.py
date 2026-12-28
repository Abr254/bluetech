from django.shortcuts import render, redirect, get_object_or_404
from .forms import DocumentForm
from .models import Document
from Startech.cloudinary_failover import upload_media


def upload_file(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.cleaned_data['file']
            result = upload_media(uploaded_file, resource_type='raw', folder='documents')
            document = form.save(commit=False)
            # Store the absolute URL as the FileField name. The custom storage's
            # url() method returns it unchanged, preserving downloads/display.
            document.file = result['secure_url']
            document.cloud_name = result['cloud_name']
            document.public_id = result['public_id']
            document.resource_type = result.get('resource_type', 'raw')
            document.save()
            return redirect('upload_file')
    else:
        form = DocumentForm()

    documents = Document.objects.all()
    return render(request, 'upload.html', {'form': form, 'documents': documents})


def download_file(request, file_id):
    document = get_object_or_404(Document, id=file_id)
    return redirect(document.file.url)


def list_files(request):
    documents = Document.objects.all()
    return render(request, 'file_list.html', {'documents': documents})
