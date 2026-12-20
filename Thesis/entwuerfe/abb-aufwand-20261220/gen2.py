import json
d = json.load(open("daten.json", encoding="utf-8"))
sk = ["geistig","körperlich","zeitlich","Leistung","Anstrengung","Frustration","Rohwert"]
lab = {"Rohwert": r"\textbf{gesamt}", "Leistung": r"Leistung$^{*}$"}
W = 5.0
def X(v, x0): return x0 + v/100*W
L = []; a = L.append
a(r"\documentclass[border=4pt]{standalone}\usepackage[T1]{fontenc}\usepackage{lmodern}\usepackage{tikz}\usepackage{xcolor}")
a(r"\definecolor{zfJa}{HTML}{6F8FAF}\begin{document}\begin{tikzpicture}[x=1cm,y=1cm,font=\small]")
def pt(filled, x, y):
    return rf"\filldraw[fill={'zfJa' if filled else 'white'},draw=black,line width=0.6pt] ({x:.3f},{y:.3f}) circle (0.08);"
def gitter(x0, ytop, ybot, titel):
    for v in (0,25,50,75,100):
        a(rf"\draw[black!{30 if v in (0,100) else 12},line width=0.3pt] ({X(v,x0):.3f},{ytop}) -- ({X(v,x0):.3f},{ybot:.2f});")
        a(rf"\node[font=\tiny,anchor=north] at ({X(v,x0):.3f},{ybot:.2f}) {{{v}}};")
    a(rf"\node[font=\scriptsize,anchor=north] at ({X(50,x0):.3f},{ybot-0.25:.2f}) {{{titel}}};")
# (a)
x0 = 2.6; y = 0.0
a(r"\node[anchor=south west,font=\bfseries] at (0,0.3) {(a) Mittel je Skala};")
for s in sk:
    if s == "Rohwert":
        y -= 0.15
        a(rf"\fill[black!6] (0,{y+0.05:.2f}) rectangle ({X(100,x0)+0.1:.2f},{y-0.75:.2f});")
    a(rf"\node[anchor=west,font=\scriptsize] at (0,{y-0.35:.2f}) {{{lab.get(s,s)}}};")
    for i, key in enumerate((r"\#74", "E")):
        yy = y - 0.18 - i*0.36
        a(rf"\node[anchor=east,font=\tiny] at ({x0-0.1:.2f},{yy:.2f}) {{{key}}};")
        c, dd = d[key]["C"][s], d[key]["D"][s]
        a(rf"\draw[black!40,line width=1pt] ({X(c,x0):.3f},{yy:.3f}) -- ({X(dd,x0):.3f},{yy:.3f});")
        a(pt(False, X(c,x0), yy)); a(pt(True, X(dd,x0), yy))
    y -= 0.8
ya = y + 0.05
gitter(x0, 0.15, ya, "Beanspruchung (0 gering, 100 hoch)")
# (b)
x1 = X(100,x0) + 1.9
a(rf"\node[anchor=south west,font=\bfseries] at ({x1-1.0:.2f},0.3) {{(b) gesamt je Proband}};")
y = -0.2
for ps in (["P03","P07","P05","P09"], ["P04","P08","P06","P10"]):
    for p in ps:
        a(rf"\node[anchor=west,font=\scriptsize] at ({x1-1.0:.2f},{y:.2f}) {{{p}}};")
        a(pt(False, X(d[p]["C"]["Rohwert"],x1), y)); a(pt(True, X(d[p]["D"]["Rohwert"],x1), y))
        y -= 0.42
    y -= 0.2
gitter(x1, 0.0, y+0.25, "Beanspruchung (0 gering, 100 hoch)")
yl = min(ya, y) - 0.95
a(pt(False, 0.2, yl)); a(rf"\node[anchor=west,font=\scriptsize] at (0.32,{yl:.2f}) {{unter C (ohne Kuratieren)}};")
a(pt(True, 4.3, yl)); a(rf"\node[anchor=west,font=\scriptsize] at (4.42,{yl:.2f}) {{unter D (mit Kuratieren)}};")
a(rf"\node[anchor=west,font=\scriptsize] at (0.05,{yl-0.42:.2f}) {{gesamt: Mittel der sechs Skalen.\quad $^{{*}}$Leistung: 0 = sehr gut gelungen, 100 = misslungen.}};")
a(r"\end{tikzpicture}\end{document}")
open("vorschlag2.tex","w",encoding="utf-8").write("\n".join(L))
