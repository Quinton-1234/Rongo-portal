import pathlib, re
# 1. MODEL - add Unit to accounts/models.py
p = pathlib.Path("accounts/models.py")
t = p.read_text()
if "class Unit(" not in t:
    t += '''

class Unit(models.Model):
    programme = models.CharField(max_length=180)
    year_of_study = models.CharField(max_length=30)
    semester = models.CharField(max_length=30, default="Semester 1")
    code = models.CharField(max_length=20)
    title = models.CharField(max_length=200)
    lecturer = models.CharField(max_length=100, blank=True)
    class Meta:
        ordering = ["code"]
    def __str__(self):
        return f"{self.code} - {self.title}"
'''
    p.write_text(t)
    print("Unit model added")

# 2. VIEW - pass units to template
p = pathlib.Path("accounts/views.py")
t = p.read_text()
if "Unit" not in t.split("def exam_card")[1].split("def ")[0] if "def exam_card" in t else False:
    pass
# Replace the exam_card return to include units - do it generically
t = t.replace("from .models import ExamCardRequest", "from .models import ExamCardRequest, Unit")
if "from .models import ExamCardRequest, Unit" not in t:
    # fallback: add import after first models import
    t = t.replace("from .models import", "from .models import Unit, ", 1) if "from .models import Unit" not in t else t
# Inside exam_card, add units query before return render exam_card
if "units = Unit.objects.filter" not in t:
    t = t.replace(
        'return render(request, "accounts/pages/exam_card.html"',
        'units = Unit.objects.filter(programme=request.user.programme, year_of_study=request.user.year_of_study)\n    return render(request, "accounts/pages/exam_card.html"'
    )
# Add units to context dict - find exam_approved in that render line
t = t.replace('"exam_approved": exam_approved', '"exam_approved": exam_approved, "units": units')
t = t.replace("'exam_approved': exam_approved", "'exam_approved': exam_approved, 'units': units")
p.write_text(t)
print("View patched - check:")
print([l for l in t.splitlines() if "units" in l][:5])

# 3. TEMPLATE - replace 7 hardcoded rows with loop
import os
f = os.environ.get("F")
if f:
    p = pathlib.Path(f)
    t = p.read_text()
    # Replace from first unit row to last unit row
    start = t.find('<tr><td>1</td><td>MIC 111')
    end = t.find('</table>')
    if start != -1 and end != -1:
        loop = '{% for u in units %}<tr><td>{{ forloop.counter }}</td><td>{{ u.code }}</td><td>{{ u.title }}</td><td>{{ u.lecturer }}</td><td></td><td></td></tr>{% empty %}<tr><td colspan="6" style="text-align:center;color:#888">No units added yet for this programme / year. Admin needs to add them.</td></tr>{% endfor %}\n'
        t = t[:start] + loop + t[end:]
        p.write_text(t)
        print("Template loop added")
    else:
        print("Template rows not found - send me grep output")
