"""横着拿的版面：镜头让开右边那一栏，小摊和僵尸不再锁成直的一条。"""
VO="const vo=(k)=>{const x=k&&W>H?Math.round(W*k):0;if(x){if(!cam.view||!cam.view.enabled||cam.view.offsetX!==x||cam.view.fullWidth!==W||cam.view.fullHeight!==H)cam.setViewOffset(W,H,x,-Math.round(H*.13),W,H)}else if(cam.view&&cam.view.enabled)cam.clearViewOffset()};\n"
def view(g,s,rp):
    if g=='gary':
        s=rp(s,"function fit(){R.setSize(innerWidth",VO.replace('W','innerWidth').replace('H','innerHeight')+"function fit(){R.setSize(innerWidth")
        s=rp(s,"cam.lookAt(ready?cam.position.x*.82","vo(document.body.classList.contains('run')||$('card').hidden?0:.21);cam.lookAt(ready?cam.position.x*.82")
        s=rp(s,"cam.fov=30;cam.aspect=.8;","cam.view=null;cam.fov=30;cam.aspect=.8;")
    if g=='gary-stall':
        a="const pl=st==='play',pH=pl?$('panel').offsetHeight:0;"
        s=rp(s,a,"const pl=st==='play',ls=W>H,pH=pl&&!ls?$('panel').offsetHeight:0,pw=ls?pl?$('panel').offsetWidth:Math.min(360,W*.46):0;")
        a="cam.setViewOffset(W,FH,0,camOff,W,H);cam.lookAt(camL);"
        s=rp(s,a,"if(ls){cam.fov=2*Math.atan(Math.max(pl?.5:.36,ht*H/(W-pw)))*180/Math.PI;cam.setViewOffset(W,H,pw/2,0,W,H)}else cam.setViewOffset(W,FH,0,camOff,W,H);cam.lookAt(camL);")
        s=s.replace("$('panel').offsetHeight+","(W>H?0:$('panel').offsetHeight)+")
        s=rp(s,"{const u=st==='play';camOff=u?$('panel').offsetHeight:0;","{const u=st==='play';camOff=u&&W<=H?$('panel').offsetHeight:0;")
    if g=='gary-zombie':
        s=rp(s,"cam.fov=Math.min(72,2*Math.atan(.42*H/W)*180/Math.PI)","cam.fov=W>H?52:Math.min(72,2*Math.atan(.42*H/W)*180/Math.PI)")
        s=rp(s,"let last=0",VO+"let last=0")
        s=rp(s,"cam.lookAt(camL);cam.updateMatrixWorld();glow","vo(st==='title'?.21:0);cam.lookAt(camL);cam.updateMatrixWorld();glow")
        # 横的看得比较宽，僵尸要从更外面走进来
        s=rp(s,"function out(){","function out(){if(W>H){const e=8*W/H+2;for(let i=0;i<14;i++){const q=Math.random(),x=q<.44?HX-e-Math.random()*2:q<.88?HX+e+Math.random()*2:HX+(Math.random()*2-1)*e,z=q<.88?HZ+Math.random()*19-12:Math.random()<.6?HZ-13-Math.random()*2:HZ+9+Math.random()*2;if(Math.abs(x)<AR-.6&&Math.abs(z)<AR-.6)return[x,z]}}")
    if g=='gary-ball':
        s=rp(s,"let last=0",VO+"let last=0")
        s=rp(s,"cam.updateProjectionMatrix();cam.lookAt(camL);","vo(st==='title'?.21:0);cam.updateProjectionMatrix();cam.lookAt(camL);")
    return s
