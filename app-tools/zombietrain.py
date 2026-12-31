"""大战僵尸：僵尸开火车、一颗穿一串、进化还差什么、战报。只改商业版。"""
def view(s,rp):
    js=open('app-tools/zombietrain.js',encoding='utf-8').read()
    s=rp(s,"/* ---------- 每一步 ---------- */",js+"/* ---------- 每一步 ---------- */")
    # 火车什么时候来
    s=rp(s,"  if((crT-=dt)<=0){crT=17;","  trTick(dt);\n  if((crT-=dt)<=0){crT=17;")
    # 跟着前面那只走
    s=rp(s,"if(!stop&&!busy&&alive){const v=q.v*(q.sl>0?.45:1);q.x+=dx/d*v*dt;q.z+=dz/d*v*dt;let da=Math.atan2(dx,dz)-q.a;","if(!stop&&!busy&&alive){const v=q.v*(q.sl>0?.45:1),w_=q.tr?trWay(q):null,ux=w_?w_[0]/w_[2]:dx/d,uz=w_?w_[1]/w_[2]:dz/d;q.x+=ux*v*dt;q.z+=uz*v*dt;let da=(ux||uz?Math.atan2(ux,uz):q.a)-q.a;")
    s=rp(s,"if(d>19){const[x,z]=out();","if(d>(q.tr?34:19)){q.fo=null;const[x,z]=out();")
    # 穿透：打倒的不算次数（有上限），每多穿一只痛一成二
    s=rp(s,"s.hs.push(q);hit(q,s.d,s.vx,s.vz,s.kb);if(s.p--<=0)s.t=9});","s.hs.push(q);const n=s.hs.length;CW=s.k;hit(q,s.d*(1+.12*(n-1)),s.vx,s.vz,s.kb);if(n>1&&!s.bk)prc(s,n,q);if(q.dead&&s.rf>0)s.rf--;else if(s.p--<=0)s.t=9});")
    s=rp(s,"{p:[0,0,1,1,2,4][l-1],r:.26*P.area});SFX.shoot();","{p:[0,0,1,1,2,4][l-1],rf:[1,1,2,2,3,6][l-1],r:.26*P.area});SFX.shoot();")
    # 谁打倒的
    s=rp(s,"if(wt[k]<=0){const c=FIRE[k](wl[k]);","if(wt[k]<=0){CW=k;const c=FIRE[k](wl[k]);")
    s=rp(s,"if(t-(q.h.y||-9)<.45)return;q.h.y=t;hit(","if(t-(q.h.y||-9)<.45)return;q.h.y=t;CW='yarn';hit(")
    s=rp(s,"q.h[kk]=G.id;hit(","q.h[kk]=G.id;CW='goose';hit(")
    s=rp(s,"near(b.x,b.z,b.r,(q,dx,dz)=>hit(q,b.d,dx,dz,6))","CW='bomb';near(b.x,b.z,b.r,(q,dx,dz)=>hit(q,b.d,dx,dz,6))")
    s=rp(s,"q.h.f=t;hit(q,f.d*.4)","q.h.f=t;CW='chili';hit(q,f.d*.4)")
    s=rp(s,"function wx(dt){for(const e of EX){e.t+=dt;","function wx(dt){for(const e of EX){CW=e.k;e.t+=dt;")
    s=rp(s,"if(wl.bee){const l=wl.bee,","if(wl.bee){CW='bee';const l=wl.bee,")
    s=rp(s,"if(wl.laser){const l=wl.laser,","if(wl.laser){CW='laser';const l=wl.laser,")
    s=rp(s,"function die(q){q.dead=true;kills++;","function die(q){q.dead=true;kills++;if(CW)KW[CW]=(KW[CW]||0)+1;if(q.tr)trDie(q);")
    # 最后被谁扑倒
    s=rp(s,"if(d<q.r+.38&&!stop&&!(q.hy>.6)&&!q.hid)hurt(q.d)}bx(dt);","if(d<q.r+.38&&!stop&&!(q.hy>.6)&&!q.hid){if(hurtT<=0)LH=q.boss?(q.nm||'僵尸王'):q.el?'精英僵尸':q.tr?'僵尸火车':ZN[q.k]||'僵尸';hurt(q.d)}}{const h0=P.hp;bx(dt);if(P.hp<h0-.01&&boss)LH='僵尸王的招式'}")
    s=rp(s,"if(Math.hypot(g.x-HX,g.z-HZ)<.6){hurt(g.d);","if(Math.hypot(g.x-HX,g.z-HZ)<.6){if(hurtT<=0)LH=boss?'僵尸王丢过来的东西':'口水僵尸的口水';hurt(g.d);")
    # 升级卡、进化以后马上来两列给你试
    i=s.index("let h='';if(o.t==='w'){const p=WP[o.k].p;");j=s.index("return`<button class=\"cd ",i);s=s[:i]+"const h=evoH(o);"+s[j:]
    s=rp(s,"apply(o);if(o.t==='e'){big(","apply(o);wayS(o);if(o.t==='e'){if(!boss)trQ=5.5;big(")
    s=rp(s,"Object.keys(wl).map(k=>`<span class=\"${wl[k]===6?'ev':''}\">","Object.keys(wl).map(k=>`<span class=\"${wl[k]===6?'ev':wl[k]===5&&pl[WP[k].p]?'rdy':''}\">")
    # 领头的头上顶一颗橘子
    s=rp(s,"  for(const s of shots){const m=PJ[s.k];","  for(const q of Z)if(q.tr&&!q.dead&&(!q.fo||q.fo.dead))put(PJ.orange,q.x,2.02*q.s+Math.abs(Math.sin(q.ph*6.283))*.12,q.z,2.3,q.a,0);\n  for(const s of shots){const m=PJ[s.k];")
    s=rp(s,"'能穿过 1 只僵尸','一次丢 3 颗','能穿过 2 只僵尸'","'打倒了还会往前飞，再穿 1 只','一次丢 3 颗','打倒了还会往前飞，再穿 2 只'")
    # 每局重来
    s=rp(s,"let cur=[];function level(){","const st0_=start;start=function(...a){trReset();return st0_(...a)};let cur=[];function level(){")
    s=rp(s,"<div><span>赚到橘子</span><small>+${g} 🍊</small></div><div><span>打倒僵尸</span>","${zLine(win)}<div><span>赚到橘子</span><small>+${g} 🍊</small></div><div><span>打倒僵尸</span>")
    s=rp(s,"<div><span>等级</span><small>${lvl} 级</small></div>","")
    s=rp(s,"window.G={get bo(){return boss},","window.G={trGo,get TR(){return TR},get rep(){return{MPn,MPk,KW,LH,DRL,trN}},set trN(v){trN=v},get bo(){return boss},")
    i=s.index("</style>");s=s[:i]+"body.play #toast{top:calc(27% + 92px)}@media(orientation:landscape) and (max-height:520px){#big{top:22%!important}body.play #toast{top:calc(22% + 82px)}}.cd em.ok{color:#2f8a26!important;font-weight:900}.cd em.no{opacity:.6}#wps .rdy{box-shadow:0 0 0 2px #ffd23a,0 0 10px #ffb01e;animation:rdy 1s ease-in-out infinite}@keyframes rdy{50%{transform:scale(1.12)}}"+s[i:]
    return s
