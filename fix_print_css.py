import pathlib
p = pathlib.Path("templates/accounts/pages/exam_card.html")
t = p.read_text()
old = t[t.find("function printCard()"):]
old = old[:old.find("</script>")+9]
new = """function printCard(){var c=document.getElementById("card").outerHTML;var css="";var s=document.querySelector("style");if(s){css=s.innerHTML;}var w=window.open("","_blank");w.document.write("<html><head><title>Exam Card</title><style>"+css+"table{width:100%;border-collapse:collapse}th{background:#166534;color:white;padding:9px;text-align:left}td{border:1px solid #ccc;padding:9px}body{margin:0;font-family:Arial,sans-serif;}</style></head><body>"+c+"</body></html>");w.document.close();w.focus();setTimeout(function(){w.print();},500);}</script>"""
t = t.replace(old, new)
p.write_text(t)
print("print css fixed")
