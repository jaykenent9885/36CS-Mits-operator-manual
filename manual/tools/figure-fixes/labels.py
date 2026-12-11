import sys
from PIL import Image, ImageDraw, ImageFont
im=Image.open(sys.argv[1]).convert('RGB'); d=ImageDraw.Draw(im)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
P=[(447,40,3),(775,40,5),(430,103,11),(712,103,14),(125,863,1),(510,863,2),(827,863,12),(97,923,4),(460,923,5),(732,923,8),(280,1721,9),(527,1721,10),(960,1721,3)]
for cx,cy,n in P:
    r=21; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='white',outline='black',width=3)
    d.text((cx,cy+1),str(n),font=f,fill='black',anchor='mm')
im.save(sys.argv[2])
