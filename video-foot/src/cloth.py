# two blanket drapes with identical topology: A foot uncovered, B covered
from kit import *
nx,ny=110,80
def sim(cov):
    col=[]
    b=box('m',(0,.5,.45),(2.02,1.0,.2),None,.0);col.append(b)
    def cap(p,R):
        t=Tube('c',None,24,20).set(p,R);col.append(t.o)
    cap([(-.62,.5,.60),(-.45,.5,.63),(-.1,.52,.64),(.15,.5,.62)],[.10,.17,.155,.13])
    cap([(.1,.42,.6),(.35,.40,.665),(.55,.30,.60),(.56,.10,.585)],[.09,.075,.062,.05]);cap([(.1,.6,.6),(.4,.68,.62),(.75,.62,.585),(.88,.62,.60)],[.09,.07,.055,.06])
    if cov:cap([(.56,.10,.585),(.56,-.01,.555),(.56,-.05,.47)],[.055,.055,.06])
    for o in col:
        md=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.012;o.collision.cloth_friction=25
    v=[];L=.0
    for j in range(ny):
        for i in range(nx):
            x=-.52+1.62*i/(nx-1);g=math.exp(-((x-.56)/.17)**2);y0=-.27+(0 if cov else .345*g);y=y0+(1.24-y0)*j/(ny-1);v.append((x,y,.86+.004*math.sin(i*.9+j*.7)))
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    o=mesh('b',v,f);md=o.modifiers.new('cl','CLOTH');s=md.settings;s.quality=8;s.mass=.35;s.tension_stiffness=12;s.compression_stiffness=12;s.shear_stiffness=4;s.bending_stiffness=.35;s.air_damping=2;md.collision_settings.distance_min=.008;md.collision_settings.use_self_collision=False
    for f_ in range(1,75):S.frame_set(f_)
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);out=np.array([x.co[:] for x in e.data.vertices]);
    for q in col+[o]:bpy.data.objects.remove(q)
    return out
A=sim(False);B=sim(True);np.savez('cloth.npz',A=A,B=B,nx=nx,ny=ny);print('cloth',A.min(0),A.max(0),B.min(0),B.max(0))
