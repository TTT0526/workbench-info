import sys
from film import *
import film
r=S.render;S.cycles.samples=64;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.02;r.threads_mode='FIXED';r.threads=2;r.resolution_percentage=100
shot(8.5)
if sys.argv[1]=='b':
    r.resolution_x=2560;r.resolution_y=1440;r.resolution_percentage=75
    e=V(.42,-1.45,.21);camset(e,V(.42,.17,.20),44,4,(.1,.15,.18))
else:
    r.resolution_x=r.resolution_y=800
    camset(V(.10,-1.1,.19),V(.10,.17,.165),112,4,(.1,.15,.18))
r.filepath=sys.argv[2];bpy.ops.render.render(write_still=True)
