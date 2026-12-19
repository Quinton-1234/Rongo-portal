from django.db import migrations
def seed(apps, schema_editor):
    Unit = apps.get_model("accounts", "Unit")
    Unit.objects.all().delete()
    data = [
      ("MIC 111","HIV/AIDS and the Society","Dr. Sibour"),
      ("INS 111","Introduction to Information Technology","Mr. Abel Mulongo"),
      ("BIT 111","Fundamentals of Programming","Towett Limo"),
      ("BIT 112","Operating Systems I","Roy Obiero"),
      ("BIT 113","Mathematics for Information Technology","Dr. Joseph Kunyoria"),
      ("BIT 114","ICT and Sustainable Development","Abel Mulongo"),
      ("BIT 115","Fundamentals of Physics","Dr. Hezekiah"),
    ]
    for code,title,lec in data:
        Unit.objects.create(code=code,title=title,lecturer=lec,programme="Bachelor of Science in Information Technology",year_of_study="Year 1",semester="Semester 1")
def unseed(apps, schema_editor):
    pass
class Migration(migrations.Migration):
    dependencies = [("accounts","0006_unit")]
    operations = [migrations.RunPython(seed, unseed)]
