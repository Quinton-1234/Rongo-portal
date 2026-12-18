import pathlib
p = pathlib.Path("templates/accounts/pages/exam_card.html")
t = p.read_text()
# give the card an id if not already
t = t.replace('<div style="border:2px solid #111;', '<div id="card" style="border:2px solid #111;', 1)
# replace old print link with new button that opens a new window
old_start = t.find('<a class="no-print" href="#" onclick="window.print()')
if old_start != -1:
    old_end = t.find('</a>', old_start) + 4
    new_btn = '<button type="button" class="no-print" onclick="printCard()" style="background:#2563eb;color:white;padding:10px 18px;border:none;border-radius:999px;font-weight:600;">Print / Download Exam Card</button><script>function printCard(){var c=document.getElementById("card").outerHTML;var w=window.open("","_blank");w.document.write("<html><head><title>Exam Card</title></head><body>"+c+"<p>Carry this card + Student ID to every exam.</p></body></html>");w.document.close();w.focus();setTimeout(function(){w.print();},500);}</script>'
    t = t[:old_start] + new_btn + t[old_end:]
    p.write_text(t)
    print("print fixed")
else:
    print("print link not found - show me line with Print")
    print(t[t.find("Print"):t.find("Print")+200])
