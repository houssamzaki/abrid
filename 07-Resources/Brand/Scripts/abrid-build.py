import json, re, html
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
root = SCRIPT_DIR.parent / "Identity-Study"
root.mkdir(parents=True, exist_ok=True)
ink, ivory, green, paper = "#111311", "#EAE8D4", "#193F36", "#F4F2EC"
fonts = {w: json.loads((SCRIPT_DIR / f"abrid-font-{w}.json").read_text(encoding="utf-8-sig")) for w in ("Regular","Medium","Bold")}
def compact(d):
    return re.sub(r"-?\d+\.\d+", lambda m: f"{float(m[0]):.2f}".rstrip("0").rstrip("."), d)
def word(weight="Medium", spacing=0, wide=1):
    x = 0
    parts = []
    for i, g in enumerate(fonts[weight]):
        parts.append(f'<path transform="translate({x:.2f} 0) scale({wide if i == 0 else 1} 1)" d="{compact(g["d"])}"/>')
        x += g["advance"] * (wide if i == 0 else 1) + spacing
    return "".join(parts), x-spacing
def symbol(n):
    if n == 4:
        return '<path d="M25 96C25 48 95 72 95 24" fill="none" stroke="currentColor" stroke-width="19" stroke-linecap="round"/><circle cx="25" cy="24" r="9"/>'
    if n == 5:
        return '<path d="M25 96C25 48 95 72 95 24" fill="none" stroke="currentColor" stroke-width="15" stroke-linecap="round"/><path d="M43 94C49 68 104 76 108 43" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><circle cx="25" cy="24" r="8"/>'
    return '<path d="M17 94C18 68 32 57 55 50C76 44 86 38 87 23C88 13 104 14 104 25C103 50 87 62 63 69C43 75 34 81 33 97C32 108 16 106 17 94Z"/><circle cx="25" cy="24" r="9"/>'
specs = {
 1: ("Measured", "Medium", -1.5, 1),
 2: ("Open field", "Regular", 3.5, 1),
 3: ("Carved", "Bold", -2.5, 1.10),
 4: ("Continuum", "Medium", -1.5, 1),
 5: ("Parallel", "Medium", -1.5, 1),
 6: ("River bend", "Regular", 1, 1),
}
def logo(n, layout="horizontal", color=green):
    name, weight, spacing, wide = specs[n]
    paths, width = word(weight, spacing, wide)
    if n <= 3:
        return f'<g fill="{color}" transform="translate(10 70)">{paths}</g>', (width+20,82)
    if layout == "vertical":
        w = max(width+20, 120)
        return f'<g fill="{color}" color="{color}"><g transform="translate({(w-100)/2} 0) scale(.8333)">{symbol(n)}</g><g transform="translate(10 162)">{paths}</g></g>', (w,175)
    return f'<g fill="{color}" color="{color}"><g transform="translate(0 0)">{symbol(n)}</g><g transform="translate(139 90)">{paths}</g></g>', (width+149,120)
def svg(body,w,h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def save(name, data):
    p=root/name
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(data,encoding="utf-8")
def place(n,x,y,w,h,color=green,layout="horizontal"):
    b,(bw,bh)=logo(n,layout,color)
    s=min(w/bw,h/bh)
    return f'<g transform="translate({x+(w-bw*s)/2:.2f} {y+(h-bh*s)/2:.2f}) scale({s:.5f})">{b}</g>'
def rect(x,y,w,h,c,r=0,stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}"/>'
def txt(x,y,t,size=16,c=ink,weight=400):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}">{html.escape(t)}</text>'
for n in specs:
    for label,col in [("forest",green),("ink",ink),("ivory",ivory)]:
        for layout in (["horizontal"] if n<=3 else ["horizontal","vertical"]):
            b,(w,h)=logo(n,layout,col)
            save(f"masters/{n:02}-{layout}-{label}.svg",svg(b,round(w,2),h))
    if n>=4:
        for label,fg,bg in [("forest",green,None),("light",ivory,green),("mono",ink,None)]:
            b=f'<g fill="{fg}" color="{fg}">{symbol(n)}</g>'
            save(f"icons/{n:02}-{label}.svg",svg((rect(0,0,120,120,bg,24) if bg else "")+b,120,120))

board=rect(0,0,1600,1120,paper)
board+=txt(64,57,"ABRID  /  IDENTITY STUDIES",18,green,700)
board+=txt(64,119,"A path to legal clarity",48,ink,700)
board+=txt(64,154,"Morocco-first legal assistance  ·  Six independent studies  /  Approval board 01",20,green)
board+=txt(1300,57,"DESIGN EXPLORATION",14,green,700)
descs=["Compact spacing · medium weight","Expanded rhythm · light weight","Broad initial · bold silhouette","Original path · paired wordmark","Parallel route · finer secondary stroke","Organic bend · softened motion"]
for n in specs:
    col=(n-1)%3; row=(n-1)//3
    x=64+col*500; y=195+row*395
    bg=[ivory,paper,"#DCE3D9",green,ivory,"#E2E6DD"][n-1]
    fg=ivory if n==4 else green
    board+=rect(x,y,472,368,bg,12,"#CDD1C5")
    board+=txt(x+22,y+34,f"{n:02}  /  {'WORDMARK' if n<=3 else 'CONTINUUM'}",14,fg,700)
    board+=place(n,x+38,y+64,396,191,fg)
    board+=rect(x+22,y+273,428,1,fg)
    board+=txt(x+22,y+307,specs[n][0],24,fg,700)
    board+=txt(x+22,y+340,descs[n-1],16,fg)
board+=txt(64,1037,"01–03  /  Typography-led",18,green,700)+txt(565,1037,"04–06  /  Path-led",18,green,700)
board+=txt(1080,1037,"Select a study before final production.",17,green)
save("comparison.svg",svg(board,1600,1120))

mock=rect(0,0,1600,1000,"#DCE3D9")
mock+=txt(54,55,"ABRID  /  APPLICATION STUDIES",18,green,700)
mock+=txt(54,101,"Website & mobile",38,ink,700)
mock+=rect(54,135,1040,780,paper,20,"#BEC9BE")
mock+=rect(76,158,996,58,green,10)
mock+=place(4,92,166,136,40,ivory)
mock+=txt(710,194,"Sources     About     Français",17,ivory)
mock+=txt(117,284,"MOROCCAN LEGAL ASSISTANT",15,green,700)
mock+=txt(117,345,"Understand your legal options.",38,ink,700)
mock+=txt(117,384,"Explore Moroccan law with answers grounded in legal sources.",20,green)
mock+=rect(117,420,908,140,"#FFFFFF",14,"#BCC9BE")
mock+=txt(140,457,"Ask a question about Moroccan law…",20,"#53645A")
mock+=rect(865,493,136,46,green,8)+txt(888,523,"Ask ABRID",16,ivory,700)
mock+=txt(117,622,"Explore a topic",23,ink,700)
for i,t in enumerate(["Employment","Housing","Family law"]):
    mock+=rect(117+i*304,648,286,100,ivory,10)
    mock+=txt(137+i*304,704,t,19,green,700)
mock+=rect(117,790,908,76,"#E3E8DE",10)+txt(139,823,"Source links accompany answers.",18,green)
mock+=rect(1140,135,402,780,ink,36)
mock+=rect(1151,146,380,758,paper,29)
mock+=rect(1267,157,148,18,ink,9)
mock+=place(4,1176,193,120,42,green)
mock+=txt(1180,298,"Ask ABRID",31,ink,700)
mock+=txt(1180,333,"Your Moroccan law assistant",16,green)
mock+=rect(1178,365,326,110,"#FFFFFF",12,"#BCC9BE")
mock+=txt(1195,402,"What should I know about",17,ink)+txt(1195,428,"a rental agreement?",17,ink)
mock+=rect(1178,501,326,112,ivory,12)
mock+=txt(1195,535,"Review the applicable rules",16,green)+txt(1195,559,"and consult the cited sources.",16,green)
mock+=rect(1178,803,326,54,"#FFFFFF",12,"#BCC9BE")+txt(1195,837,"Ask a question…",16,"#53645A")
mock+=txt(54,965,"Illustrative interface using study 04. Final identity pending approval.",17,green)
save("application-studies.svg",svg(mock,1600,1000))
print(root.resolve())
