from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('social', '0001_initial')]
    operations = [
        migrations.AddField(model_name='message', name='cloud_name', field=models.CharField(blank=True, max_length=100)),
        migrations.AddField(model_name='message', name='public_id', field=models.CharField(blank=True, max_length=255)),
        migrations.AddField(model_name='message', name='resource_type', field=models.CharField(blank=True, max_length=20)),
    ]
