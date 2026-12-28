from django.db import migrations, models
import cloudinary.models


class Migration(migrations.Migration):
    dependencies = [('pdf', '0002_alter_post_media')]

    operations = [
        migrations.AlterField(
            model_name='media', name='file',
            field=cloudinary.models.CloudinaryField(blank=True, max_length=255, null=True, resource_type='auto', verbose_name='file'),
        ),
        migrations.AddField(model_name='media', name='file_url', field=models.URLField(blank=True, max_length=2048)),
        migrations.AddField(model_name='media', name='cloud_name', field=models.CharField(blank=True, max_length=100)),
        migrations.AddField(model_name='media', name='public_id', field=models.CharField(blank=True, max_length=255)),
        migrations.AddField(model_name='media', name='resource_type', field=models.CharField(blank=True, max_length=20)),
    ]
