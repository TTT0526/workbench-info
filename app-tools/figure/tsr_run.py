import sys,time;sys.path[:0]=['/tmp/claude-0/s/509460639225/scratchpad/i3d/stubs','/tmp/claude-0/s/509460639225/scratchpad/i3d/tsr-src']
import torch,numpy as np;from PIL import Image;from omegaconf import OmegaConf;t=time.time();torch.set_num_threads(4)
from tsr.system import TSR
cfg=OmegaConf.load('m-tsr/config.yaml');cfg.image_tokenizer.pretrained_model_name_or_path='dino';OmegaConf.resolve(cfg);m=TSR(cfg);ck=torch.load('m-tsr/model.ckpt',map_location='cpu',weights_only=True)
import re
def mp(k):
    k=re.sub(r'(image_tokenizer\.model)\.encoder\.layer\.',r'\1.layers.',k)
    if 'image_tokenizer.model.layers' in k:
        for a,b in[('attention.attention.query','attention.q_proj'),('attention.attention.key','attention.k_proj'),('attention.attention.value','attention.v_proj'),('attention.output.dense','attention.o_proj'),('intermediate.dense','mlp.fc1'),('.output.dense','.mlp.fc2')]:k=k.replace(a,b)
    return k
ck={mp(k):v for k,v in ck.items()}
try:m.load_state_dict(ck)
except Exception as e:
    print(str(e)[:900]);sys.exit()
m.eval();m.renderer.set_chunk_size(131072);im=Image.open('in-grey.png').resize((512,512),3)
with torch.no_grad():
    s=m([im],device='cpu');print('推算',time.time()-t);torch.save(s,'tsr.pt');me=m.extract_mesh(s,True,256,25.)[0]
me.export('tsr.ply');print('网格',len(me.vertices),len(me.faces),time.time()-t)
