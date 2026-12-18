import pathlib
p = pathlib.Path("config/settings.py")
L = p.read_text().splitlines()
# Delete lines 42,43,44 (index 41,42,43)
del L[41:44]
p.write_text("\n".join(L) + "\n")
print("DELETED 42-44")
import py_compile
py_compile.compile(str(p), doraise=True)
print("PYTHON OK")
