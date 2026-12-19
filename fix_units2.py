import pathlib
p = pathlib.Path("accounts/views.py")
t = p.read_text()
old = [l for l in t.splitlines() if "units = Unit.objects.filter" in l]
print("OLD:", old)
new = '''    _ymap = {"First Year":"Year 1","Second Year":"Year 2","Third Year":"Year 3","Fourth Year":"Year 4","Year 1":"Year 1","Year 2":"Year 2","Year 3":"Year 3","Year 4":"Year 4"}
    _ynorm = _ymap.get(request.user.year_of_study, request.user.year_of_study)
    units = Unit.objects.filter(programme__iexact=request.user.programme, year_of_study__in=[request.user.year_of_study, _ynorm])'''
for line in old:
    t = t.replace(line, new)
p.write_text(t)
print("patched")
