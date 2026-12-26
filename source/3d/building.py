"""Night workshop. Outputs gate_00..gate_NN (lights off), lamps and cool (light-only layers to screen-blend on top)."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
TEST='test' in ARGS
W,H=(500,440) if TEST else (1000,880)
s=reset(W,H,48 if TEST else 160)
P=math.pi
WALL=mat('#34607F',.55); WALL2=mat('#2A4F6B',.6); TRIM=mat('#E07A3F',.4); CONC=mat('#6F8797',.85); DARK=mat('#0F2438',.5)
ASPH=mat('#24425A',.9); PAPER=mat('#EFE9DD',.45); STEEL=mat('#AFC3D0',.35,.6); RUB=mat('#0B1722',.7); WOOD=mat('#C08A55',.7); CARD=mat('#C99A67',.8)
GLASSDK=mat('#0A1A28',.08,0,0,'glassdk',1); STRIPE=mat('#EFE9DD',.7); LEAF=mat('#3F7F66',.7)

# diorama base
poly(rrect(13.2,11.4,.9),.7,(0,0,-.35),mat('#3E6E8E',.6),bevel=.08); poly(rrect(12.9,11.1,.8),.06,(0,0,.0),ASPH,bevel=.02)
# shell: back building volume from x -4.6..4.6, y -0.6..4.4, h 4
X0,X1,Y0,Y1,HH=-4.7,4.7,-.4,4.4,3.9
G0,G1,GH=-3.9,-.3,2.95
T=.22
def wall(x0,x1,z0,z1,y=Y0): box((x1-x0,T,z1-z0),((x0+x1)/2,y,(z0+z1)/2),WALL,.01)
wall(X0,G0,0,HH); wall(G0,G1,GH,HH); wall(G1,.45,0,HH); wall(.45,1.5,2.3,HH); wall(1.5,2.0,0,HH); wall(2.0,4.0,0,1.05); wall(2.0,4.0,2.35,HH); wall(4.0,X1,0,HH)
box((T,Y1-Y0,HH),(X1,(Y0+Y1)/2,HH/2),WALL2,.01); box((T,Y1-Y0,HH),(X0,(Y0+Y1)/2,HH/2),WALL2,.01); box((X1-X0,T,HH),(0,Y1,HH/2),WALL2,.01)
box((X1-X0,Y1-Y0,.15),(0,(Y0+Y1)/2,HH-.3),CONC,.01)
# corrugation
def blocked(x,z): return (G0-.12<x<G1+.12) or (.35<x<1.6) or (1.9<x<4.1)
x=X0+.12
while x<X1:
    if not blocked(x,0): box((.07,.05,HH-.5),(x,Y0-T/2-.02,(HH-.5)/2+.12),WALL,.015)
    else: 
        z0=GH+.12 if x<0 else 2.47
        box((.07,.05,HH-.38-z0),(x,Y0-T/2-.02,(HH-.38+z0)/2),WALL,.015)
    x+=.235
y=Y0+.2
while y<Y1: box((.05,.07,HH-.5),(X1+T/2+.02,y,(HH-.5)/2+.12),WALL2,.015); y+=.235
# parapet, trim, plinth
for a in ((X1-X0+.5,.34,.42,0,Y0),(X1-X0+.5,.34,.42,0,Y1)): box((a[0],a[1],a[2]),(a[3],a[4],HH),TRIM,.04)
for xx in (X0,X1): box((.34,Y1-Y0+.3,.42),(xx,(Y0+Y1)/2,HH),TRIM,.04)
box((X1-X0+.3,.3,.14),(0,Y0-.02,.07),CONC,.02); box((.3,Y1-Y0+.3,.14),(X1+.02,2,.07),CONC,.02)
# roof kit
for i in range(3):
    box((1.35,1.9,.07),(-3.2+i*1.55,2.4,HH+.22),GLASSDK,.02,(math.radians(18),0,0)); box((1.42,1.97,.05),(-3.2+i*1.55,2.41,HH+.17),STEEL,.02,(math.radians(18),0,0))
box((1.3,1.2,.7),(2.6,2.8,HH+.2),STEEL,.06); cyl(.4,.1,(2.6,2.8,HH+.58),DARK); cyl(.16,1.1,(3.9,3.6,HH+.3),STEEL); cyl(.26,.12,(3.9,3.6,HH+.9),STEEL)
# gate frame + slats
for xx in (G0,G1): box((.16,.34,GH+.1),(xx,Y0-.03,GH/2),DARK,.02)
box((G1-G0+.16,.36,.2),((G0+G1)/2,Y0-.03,GH+.03),DARK,.02)
SL=[]; n=15; sh=GH/n
for i in range(n):
    m=TRIM if i==0 else STEEL
    SL.append(box((G1-G0-.1,.07,sh*.93),((G0+G1)/2,Y0+.02,sh*(i+.5)),m,.03))
def gate(t):
    for i,o in enumerate(SL):
        z=sh*(i+.5)+t*(GH-.12); o.location.z=z; o.hide_render=z>GH+.3
# interior
box((X1-X0-.4,Y1-Y0-.3,.05),(0,2,.05),mat('#9AA9B2',.7),.01); box((.1,Y1-Y0-.3,HH-.5),(.1,2.1,(HH-.5)/2),PAPER,.01)
box((3.7,.05,3.2),(-2.1,4.2,1.7),mat('#F3E3C8',.8),.01)
inside=[area((-2.1,2.0,3.45),(-2.1,2.0,0),2.6,190,'#FFD9A0'),area((-2.1,.9,3.2),(-2.1,-3,0),1.4,60,'#FFC680')]
# van, nose to the gate
v=empty((-2.1,1.15,0))
VAN=mat('#F4F1EA',.25,0,0,'van',.8)
side=[(-1.05,.35),(-1.0,1.05),(-.62,1.22),(-.2,1.95),(.05,2.05),(2.1,2.05),(2.15,.35)]
vb=poly(side,1.75,(0,0,0),VAN,(P/2,0,P/2),.09,v)
box((1.5,.05,.62),(0,-.43,1.58),GLASSDK,.05,(math.radians(-31),0,0),v)
box((1.2,.06,.2),(0,-1.07,.72),DARK,.03,parent=v); box((1.78,.12,.24),(0,-1.05,.42),DARK,.05,parent=v)
for xx in (-.68,.68): box((.3,.07,.2),(xx,-1.06,.86),mat('#FFF3D0',.2,0,2.2,'hl'),.05,parent=v)
box((.42,.02,.1),(0,-1.12,.42),PAPER,.01,parent=v); box((.16,.02,.16),(0,-1.1,.92),TRIM,.02,(0,P/4,0),v)
for xx in (-.8,.8):
    cyl(.34,.24,(xx,-.55,.34),RUB,(0,P/2,0),.04,parent=v); cyl(.34,.24,(xx,1.45,.34),RUB,(0,P/2,0),.04,parent=v)
    box((.1,.2,.26),(xx*1.24,-.2,1.42),DARK,.04,parent=v)
# door, window
box((1.0,.08,2.25),(.97,Y0+.02,1.13),DARK,.02); box((.62,.03,.75),(.97,Y0-.04,1.6),GLASSDK,.02); cyl(.035,.3,(1.32,Y0-.1,1.05),STEEL)
box((2.0,.06,1.3),(3.0,Y0+.05,1.7),GLASSDK,.01)
for xx in (2.0,2.66,3.33,4.0): box((.07,.16,1.36),(xx,Y0-.06,1.7),PAPER,.01)
for zz in (1.05,2.35): box((2.1,.2,.08),(3.0,Y0-.07,zz),PAPER,.01)
# canopy
box((1.7,.85,.08),(.97,Y0-.45,2.5),TRIM,.02)
# sign
text('BUSHI',.52,(-2.95,Y0-.2,3.12),PAPER,(P/2,0,0),.03); box((.24,.06,.24),(-3.28,Y0-.2,3.3),TRIM,.01,(0,P/4,0))
# AC outdoor unit on the side wall
ac=empty((X1+.34,1.35,2.25))
box((.55,1.5,1.05),(0,0,0),PAPER,.07,parent=ac); cyl(.41,.04,(.27,-.22,0),DARK,(0,P/2,0),.01,parent=ac)
fan=empty((.3,-.22,0)); fan.parent=ac
for i in range(5):
    b=box((.02,.17,.34),(0,0,.19),STEEL,.01); b.parent=fan
    e=empty(); e.parent=fan; e.rotation_euler=(i*2*P/5,0,0); b.parent=e
for r in (.14,.26,.38): torus(r,.011,(.315,-.22,0),STEEL,(0,P/2,0),ac)
for i in range(6): box((.03,.34,.03),(.28,.5,-.32+i*.13),STEEL,.01,parent=ac)
for yy in (-.55,.55): box((.5,.06,.06),(-.05,yy,-.56),DARK,.01,parent=ac)
tube([(X1+.2,2.2,2.0),(X1+.2,2.45,2.0),(X1+.2,2.5,1.6),(X1+.2,2.5,.2)],.045,PAPER)
# yard: stripes, pallets, cones, forklift, bushes, post
for xx in (G0-.1,G1+.1): box((.1,3.6,.02),(xx,-2.6,.04),STRIPE,.005)
for i in range(4): box((.1,.9,.02),(3.2+i*.75,-4.5,.04),STRIPE,.005,(0,0,-.6))
def pallet(px,py,rz,stack):
    e=empty((px,py,.05),(0,0,rz))
    for i in range(5): box((1.3,.2,.05),(0,-.52+i*.26,.2),WOOD,.01,parent=e)
    for i in (-.55,0,.55): box((.12,1.24,.13),(i,0,.1),WOOD,.01,parent=e)
    for (bx,by,bz,sx,sy,sz) in stack:
        box((sx,sy,sz),(bx,by,.23+bz+sz/2),CARD,.03,parent=e); box((sx+.005,.1,sz+.005),(bx,by,.23+bz+sz/2),PAPER,.01,parent=e)
pallet(3.0,-2.1,.12,[(-.3,-.28,0,.58,.55,.5),(.32,-.28,0,.6,.55,.62),(-.28,.32,0,.6,.56,.62),(.34,.32,0,.56,.56,.5),(0,0,.62,.6,.55,.42)])
pallet(5.2,-1.2,-.1,[(0,0,0,1.15,1.05,.7)])
def cone(px,py):
    box((.42,.42,.05),(px,py,.06),TRIM,.03); cyl(.15,.55,(px,py,.34),TRIM,r2=.04,bevel=.01); cyl(.118,.12,(px,py,.36),PAPER,r2=.095,bevel=.0)
cone(-4.6,-4.1); cone(-5.3,-3.2)
f=empty((1.0,-3.9,.03),(0,0,math.radians(58)))
box((1.35,.95,.55),(.1,0,.55),TRIM,.12,parent=f); box((.45,.95,.5),(.72,0,.85),TRIM,.14,parent=f); box((.5,.6,.12),(.2,0,.9),DARK,.05,parent=f); box((.12,.6,.5),(.46,0,1.15),DARK,.05,parent=f)
for yy in (-.42,.42):
    tube([(-.5,yy,.8),(-.38,yy,1.95),(.75,yy,1.95),(.85,yy,1.0)],.035,DARK,parent=f,smooth=False)
    cyl(.27,.2,(-.4,yy*1.08,.27),RUB,(P/2,0,0),.04,parent=f); cyl(.23,.2,(.62,yy*1.08,.23),RUB,(P/2,0,0),.04,parent=f)
    box((.09,.09,2.1),(-.72,yy*.7,1.12),STEEL,.02,parent=f); box((.95,.12,.05),(-1.25,yy*.55,.16),STEEL,.015,parent=f)
box((1.2,.95,.05),(.17,0,1.98),DARK,.02,parent=f); box((.06,.8,.4),(-.8,0,.36),DARK,.02,parent=f)
for (bx,by,r) in ((-5.6,-.9,.5),(-5.7,.1,.38),(5.75,3.6,.5),(5.7,4.4,.36)):
    for k in range(5): ball(r*(.62+.1*(k%3)),(bx+.22*math.cos(k*1.4),by+.22*math.sin(k*1.4),.32+.13*(k%2)),LEAF)
# Arben, with his phone
a=empty((-.35,-4.55,.03),(0,0,math.radians(-28)),1.12)
SKIN=mat('#D9A47E',.6); VEST=mat('#F0A05C',.6); JEAN=mat('#0F2438',.7)
for xx in (-.12,.12): cyl(.1,.62,(xx,0,.36),JEAN,bevel=.03,parent=a); box((.18,.3,.12),(xx,-.04,.06),RUB,.05,parent=a)
cyl(.25,.62,(0,0,.94),VEST,r2=.2,bevel=.08,parent=a); cyl(.252,.07,(0,0,.86),PAPER,r2=.245,bevel=0,parent=a); ball(.17,(0,-.01,1.42),SKIN,parent=a)
ball(.2,(0,0,1.47),PAPER,(1,1,.8),a); cyl(.235,.03,(0,-.03,1.47),PAPER,parent=a)
tube([(.23,0,1.17),(.33,-.1,.95),(.16,-.33,1.02)],.062,VEST,parent=a); tube([(-.23,0,1.17),(-.31,.0,.9),(-.27,-.05,.68)],.062,VEST,parent=a)
box((.14,.03,.25),(.12,-.38,1.1),DARK,.02,(math.radians(-25),0,0),a)
scr=box((.12,.01,.22),(.12,-.362,1.105),mat('#8FD0F0',.3,0,3,'scr'),.005,(math.radians(-25),0,0),a)
# lamps
post=(-5.3,-2.0)
cyl(.06,3.4,(*post,1.7),DARK); tube([(*post,3.35),(-5.25,-2.05,3.6),(-4.7,-2.35,3.62)],.05,DARK); box((.5,.24,.09),(-4.6,-2.4,3.6),DARK,.03,(0,0,-.5))
WARM='#FFCB7A'
glow_on=[]
def bulb(size,loc,rot=(0,0,0),st=14):
    o=box(size,loc,mat(WARM,.4,0,st,'lamp%s'%st),.01,rot); glow_on.append(o); return o
bulb((.4,.16,.03),(-4.6,-2.4,3.54),(0,0,-.5)); bulb((.7,.2,.03),(.97,Y0-.5,2.44)); bulb((1.94,.02,1.24),(3.0,Y0+.0,1.7),st=2.6); bulb((.58,.012,.7),(.97,Y0-.06,1.6),st=2.2)
lampL=[area((-4.55,-2.45,3.5),(-4.1,-2.9,0),.35,230,WARM),area((.97,Y0-.5,2.4),(.97,Y0-1.2,0),.6,120,WARM),area((3.0,Y0-.2,1.8),(3.0,-3.4,0),1.3,130,WARM),point((-2.1,Y0-.55,3.75),14,WARM,.05),point((-3.3,Y0-.55,3.75),8,WARM,.05)]
coolL=[area((X1+.8,1.2,2.2),(X1+1.2,.9,0),.8,70,'#6FC8FF'),point((X1+.75,1.1,2.3),14,'#8FD8FF',.2)]
led=box((.02,.16,.05),(X1+.63,1.85,2.6),mat('#7FD6FF',.3,0,18,'led'),.005)
# ambient night light
key=[area((-9,-10,13),(0,0,0),7,3000,'#A9CBEA'),area((12,-4,7),(2,0,1),6,1300,'#7FA8D0'),area((2,12,9),(0,2,2),6,900,'#F0A05C')]
b=world('#3D6590',.9)
camera((13.5,-19,14.5),(.1,-.35,1.2),ortho=17.7)
def on(objs,v):
    for o in objs: o.hide_render=not v
def amb(v): on(key,v); b.inputs[1].default_value=.9 if v else 0
on(glow_on+lampL+coolL+[led],False)
if TEST:
    gate(.75); on(glow_on+lampL,True); render('building_test'); sys.exit()
N=12
if 'layers' not in ARGS:
    for i in range(N+1): gate(i/N); render('gate_%02d'%i)
# light layers are rendered with the gate open, so its slats never print over the van
gate(1); amb(False); on(inside,False); scr.hide_render=True
for m in bpy.data.materials:
    if m.name=='hl': next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=0
on(glow_on+lampL,True); render('lamps'); on(glow_on+lampL,False); on(coolL+[led],True); render('cool')
