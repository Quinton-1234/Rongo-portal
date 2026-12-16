import pathlib, re
# --- VIEWS: add 7 page views ---
p = pathlib.Path("accounts/views.py")
t = p.read_text()
if "def exam_card" not in t:
    t += """
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
@login_required
def exam_card(request): return render(request, 'accounts/pages/exam_card.html')
@login_required
def pay_fee(request): return render(request, 'accounts/pages/pay_fee.html')
@login_required
def timetable(request): return render(request, 'accounts/pages/timetable.html')
@login_required
def evaluations(request): return render(request, 'accounts/pages/evaluations.html')
@login_required
def gown(request): return render(request, 'accounts/pages/gown.html')
@login_required
def rules(request): return render(request, 'accounts/pages/rules.html')
@login_required
def settings_page(request): return render(request, 'accounts/pages/settings_page.html')
"""
    p.write_text(t)
print("views wired")

# --- URLS: add 7 paths ---
p = pathlib.Path("accounts/urls.py")
t = p.read_text()
adds = """    path('exam-card/', views.exam_card, name='exam_card'),
    path('pay-fee/', views.pay_fee, name='pay_fee'),
    path('timetable/', views.timetable, name='timetable'),
    path('evaluations/', views.evaluations, name='evaluations'),
    path('gown/', views.gown, name='gown'),
    path('rules/', views.rules, name='rules'),
    path('settings/', views.settings_page, name='settings_page'),
"""
if "name='exam_card'" not in t:
    # insert before last ] in urlpatterns
    idx = t.rfind("]")
    t = t[:idx] + adds + t[idx:]
    p.write_text(t)
print("urls wired")
