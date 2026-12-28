from django.db import migrations, models
import cloudinary.models


class Migration(migrations.Migration):
    dependencies = [('video', '0001_initial')]

    operations = [
        migrations.AlterField(
            model_name='video', name='video',
            field=cloudinary.models.CloudinaryField(blank=True, max_length=255, null=True, resource_type='video', verbose_name='video'),
        ),
        migrations.AddField(model_name='video', name='video_url', field=models.URLField(blank=True, max_length=2048)),
        migrations.AddField(model_name='video', name='cloud_name', field=models.CharField(blank=True, max_length=100)),
        migrations.AddField(model_name='video', name='public_id', field=models.CharField(blank=True, max_length=255)),
    ]
