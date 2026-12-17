from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [("accounts", "0001_initial"),]
    operations = [
        migrations.AddField(model_name="user", name="date_of_birth", field=models.DateField(blank=True, null=True)),
        migrations.AddField(model_name="user", name="gender", field=models.CharField(blank=True, choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")], max_length=20)),
        migrations.AddField(model_name="user", name="campus", field=models.CharField(blank=True, default="Rongo University - Main Campus", max_length=100)),
        migrations.AddField(model_name="user", name="phone", field=models.CharField(blank=True, max_length=30)),
    ]
