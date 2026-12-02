"""Draws homelab-finance-icon.png (1024x1024, the Plaid app profile icon). Needs Pillow: python tools/homelab_finance_icon.py"""
from PIL import Image, ImageDraw
N=4096; img=Image.new("RGB",(N,N)); px=img.load()
top=(18,94,110); bot=(14,36,72)                      # teal to navy
for y in range(N):
    t=y/(N-1); c=tuple(round(a+(b-a)*t) for a,b in zip(top,bot))
    for x in range(N): px[x,y]=c
d=ImageDraw.Draw(img); W=(255,255,255); G=(94,234,170)
s=N/1024
def P(*pts): return [(x*s,y*s) for x,y in pts]
lw=int(46*s)
# house: roof and walls (white outline)
d.line(P((232,470),(512,230),(792,470)),fill=W,width=lw,joint="curve")
for (x,y) in P((232,470),(512,230),(792,470)): d.ellipse([x-lw/2,y-lw/2,x+lw/2,y+lw/2],fill=W)
d.rounded_rectangle(P((300,450),(724,800)),radius=int(36*s),outline=W,width=lw)
# rising bars inside, green
for i,(h) in enumerate((90,160,230)):
    x0=372+i*100; d.rounded_rectangle(P((x0,742-h),(x0+70,742)),radius=int(14*s),fill=G)
img=img.resize((1024,1024),Image.LANCZOS); img.save("homelab-finance-icon.png",optimize=True)
