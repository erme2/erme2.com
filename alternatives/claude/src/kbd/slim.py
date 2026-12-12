# Rounds path coordinates to whole units for faint background art (25% opacity): about a third smaller.
import re, sys, gzip
def slim(src, dst):
    s = open(src).read()
    def fix(m):
        d = re.sub(r'-?\d+\.\d+', lambda n: str(round(float(n.group()))), m.group(1))
        return ' d="' + d + '"'
    t = re.sub(r' d="([^"]*)"', fix, s)
    open(dst, "w").write(t)
    print(dst, len(s), "->", len(t), "gz", len(gzip.compress(t.encode())))
for f in sys.argv[1:]:
    slim(f, f.replace(".svg", ".min.svg"))
