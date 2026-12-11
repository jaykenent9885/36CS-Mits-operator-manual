import sys
from PIL import Image, ImageDraw, ImageFont
from collections import deque
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB'); W,H=im.size
g=im.convert('L'); px=g.load()
dark=lambda x,y: px[x,y]<170
B=[(335,15,560,65,3),(665,15,885,65,5),(985,20,1040,65,None),(330,78,530,128,11),(595,78,830,128,14),
   (15,838,235,888,1),(400,838,620,888,2),(710,838,945,888,12),(1080,840,1131,888,None),
   (10,898,185,948,4),(350,898,570,948,5),(625,898,840,948,8),
   (170,1695,390,1748,9),(410,1695,645,1748,10),(850,1695,1070,1748,3)]
out=im.copy(); op=out.load()
TH=235
for (x0,y0,x1,y1,n) in B:
    y0-=14; y1+=10
    X0,Y0,X1,Y1=max(0,x0-1),max(0,y0-1),min(W-1,x1+1),min(H-1,y1+1)
    keep=set(); q=deque()
    for x in range(X0,X1+1):
        for y in (Y0,Y1):
            if px[x,y]<TH: keep.add((x,y)); q.append((x,y))
    for y in range(Y0,Y1+1):
        for x in (X0,X1):
            if px[x,y]<TH and (x,y) not in keep: keep.add((x,y)); q.append((x,y))
    while q:
        cx,cy=q.popleft()
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                nx,ny=cx+dx,cy+dy
                if X0<=nx<=X1 and Y0<=ny<=Y1 and (nx,ny) not in keep and px[nx,ny]<TH:
                    keep.add((nx,ny)); q.append((nx,ny))
    for y in range(Y0+1,Y1):
        for x in range(X0+1,X1):
            if (x,y) not in keep: op[x,y]=(255,255,255)
out.save(dst)
