"""Desk objects, module icons and the retired notebook. Args: <outdir> <scene names...>"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
P=math.pi
AMB,NAVY,CREAM,STEEL,BLUE='#E8803F','#14304A','#F6F1E6','#B4C6D2','#3E6E8E'
def img_mat(path, rough=.75):
    m=bpy.data.materials.new('img'); m.use_nodes=True; nt=m.node_tree
    b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); t=nt.nodes.new('ShaderNodeTexImage')
    t.image=bpy.data.images.load(path); nt.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; return m
def sheet(w,h,m,fn,n=60,parent=None):
    """Textured page; fn(u,v) gives height so it can curl."""
    me=bpy.data.meshes.new('s'); vs=[]; fs=[]
    for j in range(n+1):
        for i in range(n+1): vs.append(((i/n-.5)*w,(j/n-.5)*h,fn(i/n,j/n)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
    me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
    for l in me.loops: a=l.vertex_index; uv.data[l.index].uv=((a%(n+1))/n,(a//(n+1))/n)
    o=bpy.data.objects.new('s',me); bpy.context.collection.objects.link(o); return finish(o,m,0,3,True,parent)
def top_cam(w,h):
    c=camera((0,0,30),(0,0,0),ortho=max(w,h)); c.rotation_euler=(0,0,0)
def desk_light(k=1,warm=True):
    area((-7,8,11),(0,0,0),3.2,1500*k,'#FFF4E4' if warm else '#FFFFFF'); area((9,-4,10),(0,0,0),8,420*k,'#FFE0C8' if warm else '#FFFFFF'); world('#FFFFFF',.55*k)

def notebook():
    W,H=10,7.8
    reset(1400,1092,160); top_cam(W*1.16,H*1.16); desk_light(1.22,False)
    PG=mat('#FFFFFF',.8); w,h=9.4,6.9; y=-.3
    poly(rrect(w+.12,h+.12,.14),.07,(.03,y-.03,.04),mat(NAVY,.5),bevel=.02)
    for i in range(7): poly(rrect(w,h,.08),.03,(.02*math.sin(i*2.1),y-.012*(7-i),.1+i*.034),PG,bevel=.006)
    def f(u,v): return .02+.34*max(0,u-.82)**1.4*max(0,.22-v)*20 + .03*math.sin(u*3)*(1-v)
    o=sheet(w,h,img_mat(OUT+'/tex_page.png'),f,90); o.location=(0,y,.345)
    M=mat('#5B6B78',.22,1); n=17
    for i in range(n):
        x=-w/2+.42+i*(w-.84)/(n-1); yt=y+h/2-.27
        cyl(.105,.02,(x,yt,.375),mat('#1B1410',.9),bevel=0)
        for dx in (-.045,.045): tube([(x+dx,yt,.2),(x+dx,yt+.02,.62),(x+dx,yt+.3,.78),(x+dx,yt+.56,.5),(x+dx,yt+.5,.05)],.034,M)
    shadow_catcher(0,40); render('notebook')

def tablet():
    W,H=10,7.8
    reset(1400,1092,128); top_cam(W*1.16,H*1.16); desk_light()
    w,h=9.75,7.55
    poly(rrect(w,h,.62,16),.5,(0,0,.27),mat('#10202E',.42,.2),bevel=.13)
    poly(rrect(w-.34,h-.34,.46,16),.04,(0,0,.52),mat('#050D15',.1,0,0,'gl',1),bevel=.015)
    for sx in (-1,1):
        for sy in (-1,1):
            c=poly(rrect(1.5,1.5,.6,14),.62,(sx*(w/2-.68),sy*(h/2-.68),.27),mat('#1D3448',.6),bevel=.1)
            k=poly(rrect(1.7,1.7,.42,14),2,(sx*(w/2-1.02),sy*(h/2-1.02),.3),None,bevel=0); k.hide_render=True; k.display_type='WIRE'
            b=c.modifiers.new('x','BOOLEAN'); b.object=k; b.operation='DIFFERENCE'
    for i in (-1,1): cyl(.05,.03,(i*.0+i*.35,h/2-.085,.53),mat('#22384A',.3),bevel=.005)
    shadow_catcher(0,40); render('tablet')

def desk(wide=False):
    r=(1800,1100) if wide else (860,1500); reset(*r,96,False)
    a=r[0]/r[1]; H=11 if wide else 18; W=H*a; top_cam(W,H)
    bpy.ops.mesh.primitive_plane_add(size=80); finish(bpy.context.object,mat('#E27A3C',.62),0,smooth=False)
    s=bpy.data.lights.new('s','SUN'); s.energy=2.1; s.angle=math.radians(3.2); s.color=(1,.95,.87); o=bpy.data.objects.new('s',s); bpy.context.collection.objects.link(o); o.rotation_euler=(math.radians(44),math.radians(-30),0)
    world('#FFE3CF',.78)
    # window frame between the sun and the desk, for soft slanted light
    fr=mat('#111111',1); e=empty((9,-13,16),(0,0,math.radians(24)))
    for i in range(-3,4): box((.8,60,.1),(i*5.2,0,0),fr,0,parent=e)
    for i in range(-3,4): box((60,.6,.1),(0,i*8.5,0),fr,0,parent=e)
    for o in e.children: o.visible_camera=False
    if wide:
        cup((.1,-H/2+.55,0),1.0); pencil((-W/2+2.6,-H/2+.7,.16),math.radians(14))
    render('desk_wide' if wide else 'desk')
def cup(l,k=1):
    e=empty(l,scale=k); C=mat('#F7F4EC',.25,0,0,'cer',.6)
    cyl(1.75,.12,(0,0,.08),C,r2=1.9,bevel=.05,parent=e); cyl(.95,1.3,(0,0,.8),C,r2=1.12,bevel=.05,parent=e); cyl(1.0,.05,(0,0,1.44),mat('#3A1D0C',.12,0,0,'cof',1),bevel=.01,parent=e); torus(1.06,.075,(0,0,1.45),C,parent=e); torus(.42,.1,(-1.25,.1,.9),C,(P/2,0,0),e)
def pencil(l,rz):
    e=empty(l,(0,0,rz)); r=(0,P/2,0)
    cyl(.15,4.6,(0,0,0),mat(NAVY,.35,0,0,'pn',.5),r,.01,6,parent=e); cyl(.15,.55,(2.57,0,0),mat('#E3B98A',.8),r,0,24,.05,parent=e); cyl(.05,.18,(2.93,0,0),mat('#111111',.4),r,0,16,.005,parent=e); cyl(.155,.35,(-2.45,0,0),mat(STEEL,.3,.9),r,.01,parent=e); cyl(.15,.3,(-2.77,0,0),mat('#D9534A',.8),r,.05,parent=e)

def badge():
    W,H=6,9
    reset(720,1080,128); top_cam(W,H); desk_light(.95)
    poly(rrect(4.5,5.7,.34,14),.14,(0,-1.45,.2),mat('#E9EFF3',.25,0,0,'holder',.7),bevel=.05)
    poly(rrect(4.22,5.05,.18,12),.05,(0,-1.7,.29),mat('#FFFFFF',.6),bevel=.01)
    poly(rrect(1.05,.24,.12,10),.03,(0,1.12,.29),mat('#0B1D2C',.9),bevel=.005)
    M=mat('#9FB0BC',.2,1)
    tube([(-.0,1.1,.3),(.0,1.25,.55),(0,1.65,.55),(0,1.8,.35)],.08,M); box((.62,.7,.2),(0,2.05,.42),M,.08); cyl(.16,.3,(0,2.05,.5),M,bevel=.03); torus(.3,.07,(0,2.55,.42),M)
    R=mat('#E8803F',.75)
    for sx in (-1,1): poly([(-.26,0),(.26,0),(.26+sx*.55,3),(-.26+sx*.55,3)],.05,(sx*.04,2.6,.42+sx*.04),R,bevel=.015)
    box((.68,.42,.16),(0,2.86,.46),mat(NAVY,.5),.05); shadow_catcher(0,40); render('badge')

def icon_scene():
    reset(264,264,160); camera((4.6,-7.4,5.4),(0,0,.98),ortho=3.35)
    area((-4,-5,7),(0,0,1),3,430,'#FFFFFF'); area((6,-2,3),(0,0,1),4,150,'#FFD9BF'); area((1,6,5),(0,0,1),3,300,'#BFE0FF'); world('#FFFFFF',.75)
def icons():
    m=lambda c,r=.42: mat(c,r,0,0,None,.25)
    A,N,C,S,B=AMB,NAVY,CREAM,STEEL,BLUE
    up=(P/2,0,0)
    def i0():
        poly([(-1.15,0),(1.15,0),(1.15,1.45),(.1,1.45),(-.1,1.7),(-1.15,1.7)],.12,(0,.3,.1),m('#C9652B'),up,.05)
        for k in range(3): poly(rrect(1.95,1.5,.08),.04,(.03*k,.16-.08*k,1.02+.07*(2-k)),m('#FFFFFF' if k%2 else C),(P/2-.06*k,0,.03*k),.01)
        poly(rrect(2.35,1.35,.14),.12,(0,-.28,.76),m(A),(P/2-.28,0,0),.05)
    def i1():
        e=empty((0,0,1.05),(math.radians(-14),0,0)); poly(rrect(2.0,2.0,.22),.22,(0,0,0),m(N),up,.07,e); poly(rrect(1.72,1.72,.1),.06,(0,-.12,0),m('#FFFFFF'),up,.02,e)
        for x,z in ((-.5,.5),(.5,.5),(-.5,-.5)): box((.56,.06,.56),(x,-.16,z),m(N),.03,parent=e); box((.36,.07,.36),(x,-.17,z),m('#FFFFFF'),.02,parent=e); box((.2,.08,.2),(x,-.18,z),m(A),.02,parent=e)
        for x,z in ((.32,-.32),(.68,-.32),(.5,-.5),(.32,-.68),(.68,-.68),(0,0),(0,.5),(0,-.5),(.4,.0),(-.4,0)): box((.16,.06,.16),(x,-.16,z),m(N),.02,parent=e)
    def i2():
        G=mat('#F0A44E',.28,.35); 
        for k in range(5): cyl(.62,.2,(-.5+.03*math.sin(k*2),.15,.13+k*.21),G,bevel=.05)
        for k in range(3): cyl(.62,.2,(.62,-.3+.03*math.sin(k*3),.13+k*.21),G,bevel=.05)
        e=empty((.55,.2,1.5),(math.radians(-8),0,math.radians(12))); cyl(.62,.24,(0,0,0),m(N),up,.06,parent=e); cyl(.5,.05,(0,-.13,0),m('#FFFFFF'),up,.01,parent=e); box((.07,.05,.34),(0,-.17,.13),m(N),.02,parent=e); box((.26,.05,.07),(.1,-.17,0),m(A),.02,parent=e); cyl(.09,.18,(0,0,.7),m(A),bevel=.03,parent=e)
    def i3():
        z=[(-.8,0)]+[(-.8+.2*k,(.14 if k%2 else 0)) for k in range(1,8)]+[(.8,0),(.8,2.1),(-.8,2.1)]
        e=empty((0,0,.05),(math.radians(-8),0,0)); poly([(x*1.13,y*1.03+.02) for x,y in ((-.8,.1),(.8,.1),(.8,2.1),(-.8,2.1))],.08,(.06,.1,0),m(N),up,.03,e); poly(z,.1,(0,0,0),m('#FFFFFF'),up,.015,e)
        for k,w in enumerate((.95,1.15,.8)): box((w,.05,.12),(-.57+w/2,-.07,1.75-k*.3),m(S),.02,parent=e)
        box((.62,.05,.2),(.26,-.07,.68),m(A),.03,parent=e); f=empty((.72,-.3,.55),(math.radians(-8),0,0)); cyl(.46,.2,(0,0,0),m('#2E8B6A'),up,.06,parent=f); poly([(-.24,.0),(-.13,.11),(-.05,.03),(.17,.24),(.27,.13),(-.05,-.2)],.08,(0,-.13,-.02),m('#FFFFFF'),up,.01,f)
    def i4():
        e=empty((-.1,0,1.02),(math.radians(-12),0,0)); poly(rrect(1.9,2.3,.16),.1,(0,.1,0),m(A),up,.04,e); poly(rrect(1.65,2.05,.1),.1,(0,0,0),m('#FFFFFF'),up,.02,e); box((.7,.14,.2),(0,-.03,1.06),m(N),.05,parent=e)
        for k,w in enumerate((1.1,.9,1.1)): box((w,.05,.1),(-.55+w/2,-.07,.65-k*.27),m(S),.02,parent=e)
        tube([(-.55,-.08,-.55),(-.4,-.08,-.3),(-.3,-.08,-.6),(-.12,-.08,-.35),(0,-.08,-.58),(.3,-.08,-.5)],.035,m(B),parent=e)
        f=empty((.62,-.45,.95),(math.radians(20),math.radians(32),0)); cyl(.15,1.5,(0,0,.25),m(N),bevel=.04,parent=f); cyl(.15,.35,(0,0,-.67),m(A),(P,0,0),0,r2=.03,parent=f); cyl(.155,.14,(0,0,-.42),mat(S,.3,.8),bevel=.02,parent=f)
    def i5():
        box((2.5,1.05,.3),(0,0,.62),m(N),.14)
        for k in range(5): cyl(.13,1.12,(-1+k*.5,0,.62),m(S),up,.03)
        for x in (-.85,.85): 
            for y in (-.35,.35): box((.15,.15,.55),(x,y,.27),m(B),.03)
        box((1.05,.85,.85),(-.15,0,1.22),m(A),.07); box((.22,.87,.87),(-.15,0,1.22),m(C),.02); box((.3,.03,.3),(.18,-.44,1.18),m('#FFFFFF'),.01)
    def i6():
        pts=[(0,-1.15),(.55,-.75),(.9,-.2),(.98,.45),(.95,.85),(.5,.95),(0,1.2),(-.5,.95),(-.95,.85),(-.98,.45),(-.9,-.2),(-.55,-.75)]
        e=empty((0,0,1.12),(math.radians(-8),0,0)); poly(pts,.34,(0,0,0),m(N),up,.1,e); poly([(x*.8,y*.8) for x,y in pts],.14,(0,-.17,0),m(A),up,.06,e); poly([(-.44,.02),(-.26,.2),(-.08,.02),(.3,.42),(.48,.24),(-.08,-.34)],.12,(0,-.28,0),m('#FFFFFF'),up,.03,e)
    def i7():
        box((1.7,1.3,.42),(0,0,.5),m(A),.14); box((1.25,1.1,.26),(0,-.1,.8),m('#F0A05C'),.11); box((1.7,.42,1.35),(0,.52,1.12),m(A),.17,(math.radians(-8),0,0))
        for x in (-.86,.86): box((.38,1.35,.8),(x,-.03,.74),m('#D06E30'),.16); 
        for x in (-.7,.7):
            for y in (-.45,.45): cyl(.075,.32,(x,y,.14),m(N),bevel=.01)
        box((.62,.2,.55),(-.2,.14,1.2),m(N),.09,(math.radians(-16),math.radians(8),0))
    def i8():
        cyl(.85,.95,(0,.1,.5),m(N),r2=.5,bevel=.22); ball(.47,(0,.05,1.42),m('#E2AF8A')); ball(.53,(0,.07,1.56),m(A),(1,1,.75)); cyl(.62,.07,(0,-.02,1.56),m(A),bevel=.03);
        e=empty((.72,-.55,.55)); cyl(.42,.18,(0,0,0),m('#2E8B6A'),up,.06,parent=e); box((.46,.1,.13),(0,-.1,0),m('#FFFFFF'),.02,parent=e); box((.13,.1,.46),(0,-.1,0),m('#FFFFFF'),.02,parent=e)
    def i9():
        for k in range(3):
            box((1.9,1.35,.55),(0,0,.32+k*.64),m(N),.1)
            box((.75,.05,.1),(.35,-.69,.32+k*.64),m(S),.02); cyl(.07,.06,(-.65,-.69,.32+k*.64),mat('#5CC79B' if k else A,.3,0,2.5,'l%d'%k),up,.01); cyl(.07,.06,(-.4,-.69,.32+k*.64),m(A),up,.01)
    for n,f in enumerate((i0,i1,i2,i3,i4,i5,i6,i7,i8,i9)):
        if n not in ONLY: continue
        icon_scene(); f(); render('icon_%d'%n)
def icons_fix():
    global ONLY; ONLY=(3,4,8); icons()
ONLY=range(10)

def retired():
    reset(1100,900,160); camera((5.2,-10.5,5.2),(.12,-.1,1.42),lens=54)
    area((-6,-6,10),(0,0,1),2.2,1900,'#FFF1DC'); area((8,-3,5),(0,0,1),6,420,'#FFFFFF'); world('#FFF3E6',.8)
    SAND=mat('#F3DFB8',.95); poly([( (3.5+.16*math.sin(5*a))*math.cos(a),(2.5+.14*math.cos(4*a))*math.sin(a)) for a in [i*2*P/72 for i in range(72)]],.42,(0,0,-.2),SAND,bevel=.18)
    WD=mat('#8A5A33',.6); e=empty((-.1,0,0),(0,0,math.radians(-24)))
    ang=math.radians(38)     # back leans this far from flat
    # deck chair: seat runs along -y, back rises toward +y
    seat=[(-1.75,.62),(-.4,.38),(.15,.42)]; 
    for sx in (-1.0,1.0):
        tube([(sx,-1.95,.68),(sx,.2,.38)],.075,WD,parent=e,smooth=False); tube([(sx,.05,.36),(sx,1.72,1.9)],.075,WD,parent=e,smooth=False)
        tube([(sx,-1.5,.0),(sx,-1.5,.64)],.07,WD,parent=e,smooth=False); tube([(sx,1.15,.0),(sx,.95,1.2)],.07,WD,parent=e,smooth=False); tube([(sx*1.08,-1.2,.98),(sx*1.08,.75,.98)],.07,WD,parent=e,smooth=False)
        tube([(sx*1.08,-1.15,.98),(sx*1.08,-1.15,.6)],.055,WD,parent=e,smooth=False)
    for y,z in ((-1.95,.68),(1.72,1.9)): tube([(-1.05,y,z),(1.05,y,z)],.075,WD,parent=e,smooth=False)
    for k in range(6):
        x=-.75+k*.3; c=mat(NAVY if k%2 else '#FFFFFF',.8)
        prof=[(-1.93,.72),(-1.2,.5),(-.3,.32),(.12,.36),(.8,.92),(1.7,1.92)]
        o=tube([(x,y,z) for y,z in prof],.03,c,parent=e); o.scale=(1,1,1)
        for a,b in zip(prof,prof[1:]):
            L=math.dist(a,b); box((.3,L+.03,.035),(x,(a[0]+b[0])/2,(a[1]+b[1])/2),c,.005,(math.atan2(b[1]-a[1],b[0]-a[0]),0,0),e)
    # the notebook
    n=empty((0,.72,1.62),(ang+math.radians(6),0,0)); n.parent=e
    w,h=1.72,2.3
    poly(rrect(w+.06,h+.06,.08),.05,(0,0,-.1),mat(NAVY,.5),bevel=.02,parent=n)
    for k in range(5): poly(rrect(w,h,.05),.03,(0,0,-.06+k*.03),mat('#F7F5EE',.8),bevel=.006,parent=n)
    pg=sheet(w,h,img_mat(OUT+'/tex_small.png'),lambda u,v:.085,4,n)
    M=mat('#7C8C98',.2,1)
    for k in range(10):
        x=-w/2+.14+k*(w-.28)/9; tube([(x,h/2-.1,.0),(x,h/2-.08,.2),(x,h/2+.08,.2),(x,h/2+.1,-.08)],.022,M,parent=n)
    G=mat('#0A1520',.08,0,0,'sg',1)
    for sx in (-.36,.36): poly([(-.29,.15),(.29,.17),(.27,-.08),(.1,-.2),(-.12,-.2),(-.27,-.06)],.06,(sx,.38,.15),G,bevel=.025,parent=n)
    box((.2,.06,.05),(0,.47,.15),G,.02,parent=n); 
    for sx in (-1,1): tube([(sx*.63,.48,.15),(sx*.88,.5,.05)],.03,G,parent=n,smooth=False)
    tube([(-.3,-.14,.12),(-.1,-.27,.13),(.14,-.27,.13),(.33,-.1,.12)],.034,mat('#D9534A',.6),parent=n)
    IK=mat(NAVY,.6); W_=mat('#FFFFFF',.5)
    # arms: one behind the head, one holding a drink; legs crossed
    tube([(-.86,.15,.0),(-1.32,.62,.12),(-1.0,1.12,.02),(-.7,1.16,-.05)],.065,IK,parent=n)
    tube([(.86,.0,.05),(1.25,-.35,.15),(1.45,-.12,.42)],.065,IK,parent=n); ball(.12,(1.45,-.1,.45),W_,parent=n)
    for sx,dy,dz in ((-.32,0,0),(.32,.1,.16)):
        tube([(sx,-.28,.72),(sx*.7,-1.0,.98+dz),(-sx*.6,-1.75,.86+dz),(-sx*1.0,-2.2,.9+dz)],.068,IK,parent=e); box((.24,.24,.42),(-sx*1.0,-2.3,1.0+dz),mat(AMB,.5) if sx<0 else mat(AMB,.5),.1,(math.radians(-14),0,0),e)
    d=empty((1.42,.4,1.62)); d.parent=e
    # parasol
    p=empty((-1.75,1.0,0),(math.radians(4),math.radians(9),0)); cyl(.055,4.2,(0,0,2.1),mat('#FFFFFF',.4),parent=p)
    N=12; R=2.05
    for k in range(N):
        a0,a1=2*P*k/N,2*P*(k+1)/N; me=bpy.data.meshes.new('u'); vs=[(0,0,4.25)]; fs=[]; st=8
        for j in range(1,st+1):
            r=R*j/st; z=4.25-1.0*(j/st)**1.9
            for q in range(5): a=a0+(a1-a0)*q/4; sag=.05*(j/st)*math.sin(P*q/4); vs.append((r*math.cos(a),r*math.sin(a),z+sag))
        for q in range(4): fs.append((0,1+q,2+q))
        for j in range(st-1):
            for q in range(4): i=1+j*5+q; fs.append((i,i+5,i+6,i+1))
        me.from_pydata(vs,[],fs); o=bpy.data.objects.new('u',me); bpy.context.collection.objects.link(o); finish(o,mat(NAVY if k%2 else '#FFFFFF',.75),0,parent=p); sld=o.modifiers.new('s','SOLIDIFY'); sld.thickness=.04
    ball(.1,(0,0,4.3),mat(AMB,.4),parent=p)
    # little table with a coffee
    t=empty((1.95,-.55,0)); cyl(.5,.07,(0,0,.72),WD,parent=t); cyl(.05,.72,(0,0,.36),WD,parent=t); cyl(.28,.05,(0,0,.04),WD,parent=t)
    cyl(.17,.4,(0,0,.96),W_,r2=.22,parent=t); cyl(.2,.02,(0,0,1.15),mat('#E8803F',.2),parent=t); tube([(.02,0,1.0),(.12,.02,1.55)],.022,mat('#D9534A',.5),parent=t,smooth=False)
    shadow_catcher(-.38,50); render('retired')

for a in ARGS: {'desk_wide':lambda:desk(True)}.get(a, globals().get(a))()
