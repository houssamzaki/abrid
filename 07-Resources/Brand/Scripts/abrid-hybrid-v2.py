from pathlib import Path
from math import hypot

# Offset the lower edge of River Bend, leaving space for the secondary stroke.
curves=[[(33,97),(34,81),(43,75),(63,69)],
        [(63,69),(87,62),(103,50),(104,25)]]
def offset(curve,t):
    p0,p1,p2,p3=curve
    u=1-t
    p=[u**3*p0[i]+3*u*u*t*p1[i]+3*u*t*t*p2[i]+t**3*p3[i] for i in range(2)]
    d=[3*u*u*(p1[i]-p0[i])+6*u*t*(p2[i]-p1[i])+3*t*t*(p3[i]-p2[i]) for i in range(2)]
    length=hypot(*d)
    return p[0]-8.5*d[1]/length,p[1]+8.5*d[0]/length
def segment(curve,a,b):
    start,end=offset(curve,a),offset(curve,b)
    def tangent(t):
        l,r=offset(curve,t-0.00001),offset(curve,t+0.00001)
        return [(r[i]-l[i])/0.00002 for i in range(2)]
    da,db=tangent(a),tangent(b)
    c1=[start[i]+da[i]*(b-a)/3 for i in range(2)]
    c2=[end[i]-db[i]*(b-a)/3 for i in range(2)]
    fmt=lambda p: f"{p[0]:.3f} {p[1]:.3f}"
    return fmt(start),"C"+fmt(c1)+" "+fmt(c2)+" "+fmt(end)
start,first=segment(curves[0],0.12,1)
_,second=segment(curves[1],0,0.80)
path="M"+start+first+second
source=Path(__file__).resolve().with_name("abrid-hybrid.py").read_text(encoding="utf-8")
source=source.replace('"River-Parallel"','"River-Parallel-v2"')
source=source.replace("M43 96C56 78 88 81 109 46",path)
source=source.replace("A finer route follows the organic curve.","A consistent offset follows the organic curve.")
exec(source)
