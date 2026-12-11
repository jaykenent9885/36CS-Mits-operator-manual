import sys, math
from PIL import Image, ImageDraw, ImageFont
im=Image.open(sys.argv[1]).convert('RGB'); px=im.load()
def dist(x,y,l):
    (x1,y1),(x2,y2)=l; dx,dy=x2-x1,y2-y1
    return abs(dy*(x-x1)-dx*(y-y1))/math.hypot(dx,dy)
def erase(pts, lines):
    for (x,y) in pts:
        if all(dist(x,y,l)>2.6 for l in lines): px[x,y]=(255,255,255)
def rect(x0,y0,x1,y1): return [(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
def ring(cx,cy,r0,r1,cond=lambda x,y:True):
    return [(x,y) for x in range(cx-r1,cx+r1+1) for y in range(cy-r1,cy+r1+1) if r0<=math.hypot(x-cx,y-cy)<=r1 and cond(x,y)]
L_tl=((349,70),(333,140))
L_11=((385,62),(460,115))
erase(rect(334,84,352,120),[L_tl])
erase(ring(446,96,17,27),[L_11])
L_a=((656,75),(641,150)); L_b=((679,75),(684,150))
erase(rect(636,80,692,124),[L_a,L_b])
erase(ring(748,100,18,26,lambda x,y:x<741 or (x<755 and y>104)),[])
erase(rect(781,86,791,124),[((792,60),(800,150))])
erase(ring(505,917,17,26,lambda x,y: x<501 or (y<908 and x<521)),[])
erase(rect(544,896,563,922),[]); erase(rect(549,896,566,937),[])
erase(rect(400,904,416,942),[((395,880),(425,1190))])
erase(ring(866,857,17,27,lambda x,y:y>838),[])
erase(rect(733,106,756,121),[]); erase(rect(540,905,549,924),[])
im.save(sys.argv[2])
