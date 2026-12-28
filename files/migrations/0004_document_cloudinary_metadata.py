from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('files', '0003_document_description_document_title')]
    operations = [
        migrations.AddField(model_name='document', name='cloud_name', field=models.CharField(blank=True, max_length=100)),
        migrations.AddField(model_name='document', name='public_id', field=models.CharField(blank=True, max_length=255)),
        migrations.AddField(model_name='document', name='resource_type', field=models.CharField(blank=True, default='raw', max_length=20)),
    ]
