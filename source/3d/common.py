"""Shared helpers for the Bushi renders. Run: blender -b --factory-startup -P 3d/<scene>.py -- <outdir>"""
import bpy, sys, math, os
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '//'
ARGS = sys.argv[sys.argv.index('--')+2:] if '--' in sys.argv else []
FONT = 'C:/Windows/Fonts/ariblk.ttf'

def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)

def reset(w, h, samples=128, transparent=True, exposure=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'
    p=bpy.context.preferences.addons['cycles'].preferences
    for t in ('HIP','OPTIX','CUDA'):
        try:
            p.compute_device_type=t; p.get_devices()
            on=[d for d in p.devices if d.type==t]
            if on:
                for d in p.devices: d.use = d.type==t
                s.cycles.device='GPU'; print('DEVICE',t,[d.name for d in on]); break
        except Exception as e: print('skip',t,e)
    s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.max_bounces=8
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=transparent
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    for v in ('Khronos PBR Neutral','Standard'):
        try: s.view_settings.view_transform=v; break
        except Exception: pass
    s.view_settings.exposure=exposure
    s.world=bpy.data.worlds.new('W'); return s

def world(color, strength):
    w=bpy.context.scene.world; w.use_nodes=True
    b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
    b.inputs[0].default_value=lin(color); b.inputs[1].default_value=strength; return b

_m={}
def mat(color, rough=.5, metal=0, emit=0, name=None, coat=0, alpha=1):
    k=(color,rough,metal,emit,name,coat,alpha)
    if k in _m:
        try: _m[k].name; return _m[k]
        except ReferenceError: pass
    m=bpy.data.materials.new(name or color); m.use_nodes=True
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(color); b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Alpha'].default_value=alpha
    if emit: b.inputs['Emission Color'].default_value=lin(color); b.inputs['Emission Strength'].default_value=emit
    _m[k]=m; return m

def finish(o, m, bevel=0, seg=3, smooth=True, parent=None):
    if m: o.data.materials.append(m)
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'
    if smooth and o.type=='MESH':
        for f in o.data.polygons: f.use_smooth=True
        n=o.modifiers.new('n','WEIGHTED_NORMAL'); n.keep_sharp=True
    if parent: o.parent=parent
    return o

def box(size, loc, m, bevel=.03, rot=(0,0,0), parent=None, seg=3):
    x,y,z=[v/2 for v in size]
    me=bpy.data.meshes.new('box')
    me.from_pydata([(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[],
        [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    o=bpy.data.objects.new('box',me); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler=rot
    return finish(o,m,min(bevel,min(size)*.49),seg,True,parent)

def cyl(r, h, loc, m, rot=(0,0,0), bevel=.02, v=48, r2=None, parent=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=rot)
    return finish(bpy.context.object,m,bevel,3,True,parent)

def ball(r, loc, m, scale=(1,1,1), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=loc)
    o=bpy.context.object; o.scale=scale; return finish(o,m,0,3,True,parent)

def torus(R, r, loc, m, rot=(0,0,0), parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,minor_segments=20,location=loc,rotation=rot)
    return finish(bpy.context.object,m,0,3,True,parent)

def tube(pts, r, m, cyclic=False, parent=None, smooth=True):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True
    s=c.splines.new('NURBS' if smooth else 'POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyclic
    if smooth: s.use_endpoint_u=not cyclic; s.order_u=3; c.resolution_u=16
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m)
    if parent: o.parent=parent
    return o

def text(body, size, loc, m, rot=(0,0,0), depth=.02, parent=None, align='LEFT'):
    c=bpy.data.curves.new('x','FONT'); c.body=body; c.size=size; c.extrude=depth; c.align_x=align
    c.font=bpy.data.fonts.load(FONT,check_existing=True); c.materials.append(m)
    o=bpy.data.objects.new('x',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    return o

def poly(pts, depth, loc, m, rot=(0,0,0), bevel=.03, parent=None):
    """Extrude a 2D outline (x,y) along z."""
    n=len(pts); me=bpy.data.meshes.new('p')
    v=[(x,y,-depth/2) for x,y in pts]+[(x,y,depth/2) for x,y in pts]
    me.from_pydata(v,[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    return finish(o,m,bevel,3,True,parent)

def rrect(w,h,r,n=10):
    out=[]
    for cx,cy,a in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        out+=[(cx+r*math.cos(math.radians(a+90*i/n)),cy+r*math.sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return out

def empty(loc=(0,0,0), rot=(0,0,0), scale=1):
    o=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3; return o

def area(loc, target, size, power, color='#FFFFFF', shape='DISK'):
    l=bpy.data.lights.new('a','AREA'); l.shape=shape; l.size=size; l.energy=power; l.color=lin(color)[:3]
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); aim(o,loc,target); return o

def point(loc, power, color, r=.1):
    l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=lin(color)[:3]; l.shadow_soft_size=r
    o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=loc; return o

def aim(o, loc, target):
    o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()

def camera(loc, target, ortho=None, lens=70, up=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o)
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    else: c.lens=lens
    aim(o,loc,target)
    if up is not None: o.rotation_euler=up
    bpy.context.scene.camera=o; return o

def shadow_catcher(z=0, size=60):
    bpy.ops.mesh.primitive_plane_add(size=size,location=(0,0,z)); o=bpy.context.object; o.is_shadow_catcher=True; return o

def render(name):
    bpy.context.scene.render.filepath=os.path.join(OUT,name+'.png'); bpy.ops.render.render(write_still=True); print('OK',name)
