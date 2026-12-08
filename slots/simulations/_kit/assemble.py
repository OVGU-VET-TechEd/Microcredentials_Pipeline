"""Assemble self-contained simulation files: python3 assemble.py <src.html> <out.html>
src has markers: /*KIT-CSS*/ and /*KIT-JS*/ which get replaced by kit.css / kit.js."""
import sys, pathlib
here = pathlib.Path(__file__).parent
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
t = src.read_text()
t = t.replace("/*KIT-CSS*/", (here / "kit.css").read_text()).replace("/*KIT-JS*/", (here / "kit.js").read_text())
out.write_text(t)
print("wrote", out)
