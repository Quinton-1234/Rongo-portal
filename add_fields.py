import pathlib
p = pathlib.Path.cwd()/"accounts"/"models.py"
t = p.read_text()
if "date_of_birth" not in t:
    t = t.replace(
        "    role = models.CharField(",
        "    date_of_birth = models.DateField(null=True, blank=True)\n    gender = models.CharField(max_length=20, blank=True, choices=[(\"Male\",\"Male\"),(\"Female\",\"Female\"),(\"Other\",\"Other\")])\n    campus = models.CharField(max_length=100, blank=True, default=\"Rongo University - Main Campus\")\n    phone = models.CharField(max_length=30, blank=True)\n    role = models.CharField("
    )
    p.write_text(t)
    print("MODEL PATCHED")
# Create migration
mig_dir = pathlib.Path.cwd()/"accounts"/"migrations"
mig_dir.mkdir(exist_ok=True)
existing = sorted([f.name for f in mig_dir.glob("0*.py")])
print("EXISTING MIGRATIONS:", existing)
num = "0002" if len(existing) <= 1 else f"{len(existing)+1:04d}"
# find latest dependency
dep = existing[-1].replace(".py","") if existing else "0001_initial"
mig = mig_dir/f"{num}_profile_fields.py"
if not mig.exists():
    mig.write_text(f'''from django.db import migrations, models\n\nclass Migration(migrations.Migration):\n    dependencies = [("accounts", "{dep}"),]\n    operations = [\n        migrations.AddField(model_name="user", name="date_of_birth", field=models.DateField(blank=True, null=True)),\n        migrations.AddField(model_name="user", name="gender", field=models.CharField(blank=True, choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")], max_length=20)),\n        migrations.AddField(model_name="user", name="campus", field=models.CharField(blank=True, default="Rongo University - Main Campus", max_length=100)),\n        migrations.AddField(model_name="user", name="phone", field=models.CharField(blank=True, max_length=30)),\n    ]\n''')
    print("MIGRATION CREATED:", mig.name, "dep:", dep)
print("DONE")
