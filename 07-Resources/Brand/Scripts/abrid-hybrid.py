from pathlib import Path

SCRIPT_DIR=Path(__file__).resolve().parent
code=(SCRIPT_DIR/"abrid-build.py").read_text(encoding="utf-8")
exec(code.split("for n in specs:")[0])
root=SCRIPT_DIR.parent/"River-Parallel"
root.mkdir(exist_ok=True)
old_symbol=symbol
def symbol(n):
    if n!=7:
        return old_symbol(n)
    return old_symbol(6)+'<path d="M43 96C56 78 88 81 109 46" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>'
specs[7]=("River Bend + Parallel","Regular",1,1)
for layout in ("horizontal","vertical"):
    for label,col in (("forest",green),("ink",ink),("ivory",ivory)):
        b,(w,h)=logo(7,layout,col)
        save(f"masters/{layout}-{label}.svg",svg(b,round(w,2),h))
for label,fg,bg in (("forest",green,None),("app",ivory,green),("mono",ink,None)):
    b=f'<g fill="{fg}" color="{fg}">{symbol(7)}</g>'
    save(f"icons/{label}.svg",svg((rect(0,0,120,120,bg,24) if bg else "")+b,120,120))
board=rect(0,0,1600,690,paper)
board+=txt(56,53,"ABRID  /  IDENTITY DEVELOPMENT",18,green,700)
board+=txt(56,111,"River Bend + Parallel",44,ink,700)
board+=txt(56,150,"A finer route follows the organic curve.",20,green)
for i,(n,title,desc) in enumerate([(6,"River Bend","Organic path"),(5,"Parallel","Geometric path with secondary route"),(7,"Combined","Organic path with secondary route")]):
    x=56+i*500
    bg=green if n==7 else ivory
    fg=ivory if n==7 else green
    board+=rect(x,190,472,410,bg,12,"#CDD1C5")
    board+=txt(x+22,224,f"0{n}  /  {'PROPOSAL' if n==7 else 'SOURCE'}",14,fg,700)
    board+=place(n,x+32,245,408,205,fg)
    board+=rect(x+22,470,428,1,fg)
    board+=txt(x+22,510,title,24,fg,700)
    board+=txt(x+22,547,desc,16,fg)
board+=txt(56,650,"Hybrid study  /  Review version",17,green,700)
save("comparison.svg",svg(board,1600,690))
mock=code[code.index("mock=rect"):code.index('save("application-studies.svg"')]
mock=mock.replace("place(4,","place(7,").replace("study 04","the combined study")
exec(mock)
save("application-mockups.svg",svg(mock,1600,1000))
