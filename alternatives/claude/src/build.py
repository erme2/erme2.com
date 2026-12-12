import sys, os, importlib
names = sys.argv[1:] or ["blueprint","flow","circuit","whiteboard","xmas"]
for n in names:
    m = importlib.import_module("d_"+n)
    os.makedirs(f"out/{n}", exist_ok=True)
    open(f"out/{n}/index.html","w").write(m.render())
    print("built", n)
import d_blueprint
os.makedirs("out/blueprint-violet", exist_ok=True)
open("out/blueprint-violet/index.html","w").write(d_blueprint.render("violet")); print("built blueprint-violet")
import d_index
open("out/index.html","w").write(d_index.render()); print("built index")
