from django.db import migrations, models
class Migration(migrations.Migration):
    dependencies = [("accounts", "0002_profile_fields")]
    operations = [migrations.AddField(model_name="user", name="profile_picture", field=models.FileField(blank=True, null=True, upload_to="profile_pics/"))]
