import json, shutil
from pathlib import Path

SCRIPT_DIR=Path(__file__).resolve().parent
src=SCRIPT_DIR.parent/"Identity-Study"
out=SCRIPT_DIR.parent/"River-Bend"
out.mkdir(exist_ok=True)
for folder in ("masters","icons"):
    (out/folder).mkdir(exist_ok=True)
    for p in (src/folder).glob("06-*"):
        if p.suffix==".svg":
            shutil.copy2(p,out/folder/p.name.replace("06-","river-bend-"))
shutil.copy2(src/"icons/06.ico",out/"icons/favicon.ico")
shutil.copy2(src/"OFL.txt",out/"OFL.txt")

# Reuse the study's exact drawing functions and interface layout.
code=(SCRIPT_DIR/"abrid-build.py").read_text(encoding="utf-8")
exec(code.split("for n in specs:")[0])
root=out
paths,width=word("Regular",1,1)
save("masters/wordmark-forest.svg",svg(f'<g fill="{green}" transform="translate(10 70)">{paths}</g>',round(width+20,2),82))
save("masters/symbol-forest.svg",svg(f'<g fill="{green}" color="{green}">{symbol(6)}</g>',120,120))
mock=code[code.index("mock=rect"):code.index('save("application-studies.svg"')]
mock=mock.replace("place(4,","place(6,").replace("study 04","River Bend")
exec(mock)
save("application-mockups.svg",svg(mock,1600,1000))
for p in (src/"png"/"masters").glob("06-*.png"):
    shutil.copy2(p,out/"masters"/p.name.replace("06-","river-bend-"))
for p in (src/"png"/"icons").glob("06-*.png"):
    shutil.copy2(p,out/"icons"/p.name.replace("06-","river-bend-"))
print(out.resolve())
