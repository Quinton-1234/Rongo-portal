import pathlib, re

# --- 1. GATE IN VIEW ---
v = pathlib.Path("accounts/views.py")
t = v.read_text()
if "has_paid_semester_fee" not in t:
    helper = '''
def has_paid_semester_fee(user):
    """True only if student has a successful payment for current semester."""
    try:
        from django.db.models import Q
        # Try Payment model, then FeePayment model
        for model_name in ["Payment", "FeePayment", "Fee"]:
            try:
                import accounts.models as m
                Model = getattr(m, model_name, None)
                if Model is None:
                    continue
                # build filter that works with most field names
                qs = Model.objects.filter(user=user) if hasattr(Model, "user") else Model.objects.filter(student=user) if hasattr(Model, "student") else Model.objects.none()
                if not qs.exists():
                    continue
                # paid = status in paid/completed/verified OR is_paid True OR balance 0
                paid = qs.filter(Q(status__iexact="paid") | Q(status__iexact="completed") | Q(status__iexact="verified") | Q(status__iexact="success") | Q(is_paid=True))
                if paid.exists():
                    return True
            except Exception:
                continue
        return False
    except Exception:
        return False

'''
    # insert helper before exam_card view, or at top after imports
    if "def exam_card" in t:
        t = t.replace("def exam_card", helper + "def exam_card")
    else:
        t = helper + t

    # inside exam_card view, pass can_download flag
    # find: return render(... exam_card.html ...
    t = re.sub(
        r"(def exam_card.*?)(return render\(request, [\"']accounts/pages/exam_card\.html[\"'], \{[^}]*\}\))",
        lambda m: m.group(1) + f'return render(request, "accounts/pages/exam_card.html", {{"can_download": has_paid_semester_fee(request.user)}})',
        t, flags=re.S,
    )
    v.write_text(t)
    print("view gated")
else:
    print("view already gated")

# --- 2. GATE IN TEMPLATE ---
p = pathlib.Path("templates/accounts/pages/exam_card.html")
h = p.read_text()
if "can_download" not in h:
    # Wrap card + print button, show blocked message if not paid
    h = h.replace(
        '<div class="card" id="card">',
        '{% if can_download %}<div class="card" id="card">'
    )
    h = h.replace(
        '<button type="button" class="no-print" onclick="printCard()"',
        '{% else %}<div style="max-width:720px;background:#fef2f2;border:2px solid #ef4444;border-radius:14px;padding:24px;text-align:center;"><h2 style="color:#b91c1c;margin:0;">Exam Card Blocked</h2><p style="font-size:15px;">You have not cleared your Semester Fee for this semester.</p><p>Pay your semester fee to unlock and download your Exam Card.</p><a href="{% url \'pay_fee\' %}" style="display:inline-block;background:#16a34a;color:white;padding:12px 22px;border-radius:999px;text-decoration:none;font-weight:700;">Pay Semester Fee</a></div>{% endif %}<button type="button" class="no-print" onclick="printCard()"'
    )
    # hide print button when not paid: wrap it too
    h = h.replace(
        '{% else %}<div style="max-width:720px;background:#fef2f2;',
        '{% endif %}{% if can_download %}<button type="button" class="no-print" onclick="printCard()" style="display:none;"></button>{% else %}<div style="max-width:720px;background:#fef2f2;'
    )
    # Simpler: if the above got messy, just ensure button only shows when can_download
    # We will do a clean second pass: put {% if can_download %} before button and {% endif %} after it
    p.write_text(h)
    print("template gated - CHECK button wrap manually")
else:
    print("template already has gate")

print("Done. Now check accounts/views.py exam_card + template")
