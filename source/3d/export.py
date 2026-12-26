"""Turn raw renders into web assets. Usage: python 3d/export.py <render dir> assets"""
import sys, os, json
from PIL import Image, ImageChops, ImageFilter
S,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); op=lambda n: Image.open(f'{S}/{n}.png').convert('RGBA')
def save(i,n,q=82): i.save(f'{O}/{n}.webp',quality=q,method=6,alpha_quality=80); print(n,i.size,os.path.getsize(f'{O}/{n}.webp')//1024,'KB')
def feather(i,p):
    """Fade baked shadows out before the picture edge so no rectangle shows."""
    w,h=i.size; m=Image.new('L',i.size,0); m.paste(255,(p,p,w-p,h-p)); m=m.filter(ImageFilter.GaussianBlur(p/2.2))
    r,g,b,a=i.split(); return Image.merge('RGBA',(r,g,b,ImageChops.multiply(a,m)))
save(feather(op('notebook'),26),'notebook',84); save(feather(op('tablet'),26),'tablet'); save(op('desk').convert('RGB'),'desk',78); save(op('desk_wide').convert('RGB'),'desk-wide',80)
b=op('badge').crop((90,0,630,1080)); m=Image.new('L',b.size,0); m.paste(255,(10,-60,530,1066)); m=m.filter(ImageFilter.GaussianBlur(5))
R,G,B_,A=b.split(); save(Image.merge('RGBA',(R,G,B_,ImageChops.multiply(A,m))),'badge',84)
r=feather(op('retired'),34); save(r.resize((900,736)),'retired',84)
sheet=Image.new('RGBA',(1680,168))
for k in range(10): sheet.paste(op(f'icon_{k}').resize((168,168),Image.LANCZOS),(k*168,0))
save(sheet,'icons',86)
base=op('gate_00'); W,H=base.size; bb=base.getbbox(); pad=6; box=(0,max(0,bb[1]-pad),W,min(H,bb[3]+pad)); base=base.crop(box); BW,BH=base.size
save(base,'yard',84)
fr=[op('gate_%02d'%i).crop(box) for i in range(13)]
d=ImageChops.difference(fr[0].convert('RGB'),fr[-1].convert('RGB')).convert('L').point(lambda v:255 if v>7 else 0).filter(ImageFilter.MedianFilter(5)); x0,y0,x1,y1=d.getbbox(); x0-=4;y0-=4;x1+=4;y1+=4
flat=lambda i: Image.alpha_composite(Image.new('RGBA',i.size,(8,23,38,255)),i).convert('RGB')
st=Image.new('RGB',(x1-x0,(y1-y0)*13))
for i,f in enumerate(fr): st.paste(flat(f).crop((x0,y0,x1,y1)),(0,i*(y1-y0)))
save(st,'gate',80)
for n in ('lamps','cool'):
    i=op(n).crop(box); k=Image.new('RGBA',i.size,(0,0,0,255)); k.alpha_composite(i); g=2.1 if n=='lamps' else 1.7
    save(k.convert('RGB').point(lambda v:int(255*(1-(1-v/255)**g))).resize((BW*3//5,BH*3//5)),n,76)
print(json.dumps({'yard':[BW,BH],'gate%':[round(100*v,3) for v in (x0/BW,y0/BH,(x1-x0)/BW,(y1-y0)/BH)]}))
