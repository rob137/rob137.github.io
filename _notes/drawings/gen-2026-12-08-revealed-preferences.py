import re,os
_here=os.path.dirname(os.path.abspath(__file__))
defs=re.search(r'<defs>.*?</defs>',open(os.path.join(_here,'2026-10-08-pod-bay-doors.svg')).read(),re.S).group(0)
W,H=1500,840
def build(bg,ink,grey,fill):
    o=[]; a=o.append
    def txt(x,y,t,size=28,col=None,anchor='middle'):
        a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{col or grey}">{t}</text>')
    a(f'<rect width="{W}" height="{H}" fill="{bg}"/>')
    txt(750,70,'Injury crashes per million miles',46,ink)
    txt(750,114,'same cities, 271 million driverless miles to June 2026, Waymo\'s figures',26)
    base=720; scale=135  # px per crash
    # axis
    a(f'<path d="M260 {base} Q750 {base+3} 1240 {base-1}" fill="none" stroke="{ink}" stroke-width="3"/>')
    for v,x,label,rot in [(3.77,430,'human drivers',-0.6),(0.67,870,'Waymo',0.5)]:
        h=v*scale; w=260; cx=x+w/2
        a(f'<g transform="rotate({rot} {cx} {base-h/2})"><rect x="{x}" y="{base-h}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{ink}" stroke-width="3"/></g>')
        txt(cx,base-h-22,f'{v}',44,ink)
        txt(cx,base+50,label,34,ink)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n{defs}\n'+'\n'.join(o)+'\n</svg>'
light=build('#f0eee6','#1f1f1f','#7a7a7a','#d9d4c4')
dark=build('#1f1e1d','#e8e6e1','#a9a7a2','#3a3834').replace('#1f1f1f','#e8e6e1')
open(os.path.join(_here,'2026-12-08-revealed-preferences.svg'),'w').write(light)
open(os.path.join(_here,'2026-12-08-revealed-preferences-dark.svg'),'w').write(dark)
