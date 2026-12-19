import pathlib, re, os, glob
# 1. FORMS - add profile_picture to signup + add ProfileUpdateForm
p = pathlib.Path("accounts/forms.py")
t = p.read_text()
if "ProfileUpdateForm" not in t:
    t += '''

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "profile_picture", "phone", "date_of_birth", "gender", "campus"]
'''
    # add profile_picture to signup fields if present
    t = t.replace('"registration_number", "programme"', '"registration_number", "programme", "profile_picture"')
    t = t.replace("'registration_number', 'programme'", "'registration_number', 'programme', 'profile_picture'")
    # if Meta fields list is in one line, try generic
    if "profile_picture" not in t.split("class RegistrationForm")[1].split("class ")[0]:
        t = t.replace('fields = ["first_name"', 'fields = ["first_name", "profile_picture"')
    p.write_text(t)
    print("forms.py patched")
else:
    print("ProfileUpdateForm already exists")

# 2. VIEWS - add edit_profile view
p = pathlib.Path("accounts/views.py")
t = p.read_text()
if "def edit_profile" not in t:
    t += '''

@login_required
def edit_profile(request):
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, "accounts/pages/edit_profile.html", {"form": form})
'''
    # ensure ProfileUpdateForm imported
    if "ProfileUpdateForm" not in t:
        t = t.replace("from .forms import", "from .forms import ProfileUpdateForm, ", 1) if "from .forms import" in t else t
        # fallback: add import line
        if "ProfileUpdateForm" not in t.split("def edit_profile")[0][-500:]:
            t = "from .forms import ProfileUpdateForm\n" + t
    p.write_text(t)
    print("views.py patched")
else:
    print("edit_profile already exists")

# 3. URLS - add edit-profile route
for uf in glob.glob("accounts/urls.py") + glob.glob("*/urls.py"):
    p = pathlib.Path(uf)
    t = p.read_text()
    if "edit-profile" not in t and "edit_profile" not in t:
        # insert before closing ]
        t = t.replace('path("profile"', 'path("profile/edit/", views.edit_profile, name="edit_profile"),\n    path("profile"')
        if "edit_profile" not in t:
            # generic: add before last ]
            t = t.rstrip()
            if t.endswith("]"):
                t = t[:-1] + '    path("profile/edit/", views.edit_profile, name="edit_profile"),\n]\n'
        p.write_text(t)
        print(f"urls patched: {uf}")
        break

# 4. TEMPLATE - create edit_profile.html
os.makedirs("templates/accounts/pages", exist_ok=True)
pathlib.Path("templates/accounts/pages/edit_profile.html").write_text("""{% extends "base.html" %}
{% block content %}
<h1>Edit Profile</h1>
<p>Change your name and photo here - it will show on your Exam Card.</p>
<form method="post" enctype="multipart/form-data">
{% csrf_token %}
{{ form.as_p }}
<button type="submit" style="background:#16a34a;color:white;padding:10px 18px;border:none;border-radius:8px;font-weight:bold">Save Profile</button>
</form>
<a href="{% url 'dashboard' %}">Back to Dashboard</a>
{% endblock %}
""")
print("edit_profile.html created")

# 5. SIGNUP TEMPLATE - ensure multipart for photo upload
for f in glob.glob("templates/**/signup*.html", recursive=True) + glob.glob("templates/**/register*.html", recursive=True):
    pp = pathlib.Path(f)
    tt = pp.read_text()
    if "enctype" not in tt and "<form" in tt:
        tt = tt.replace("<form", '<form enctype="multipart/form-data"', 1)
        pp.write_text(tt)
        print(f"signup enctype fixed: {f}")
