# 死守城门：两个人一起守。只改商业版（app/），原本的 gary-gate/ 不动。mkapp.py 会呼叫。
def rules(s,rp):
    s=rp(s,"return p*(o.hard?1.8:1)};return B}","return p*(o.hard?1.8:1)};B.hs=[B.h];B.ch=1;if(o.co)mkP2(B);return B}\n"+P2)
    s=s.replace("B.u.concat(B.h)","B.u.concat(B.hs)")
    s=rp(s,"function hurt(B,v,d,by,cr){if(v.dead)return;","function hurt(B,v,d,by,cr){if(v.dead||v.iv>0)return;")
    s=rp(s,"if(v.hero){v.rv=6;B.ev.push({t:'hero0'});return}","if(v.hero){v.rv=B.p2?14:6;v.rs=0;B.ev.push({t:'hero0',id:v.id});return}")
    s=rp(s,"B.j=Math.min(jMax(B),B.j+v.D.c*.07);","B.j=Math.min(jMax(B),B.j+v.D.c*.07);if(B.p2)B.p2.j=Math.min(100+B.p2.jl*40,B.p2.j+v.D.c*.07);")
    s=rp(s,"if(B.M.dr&&by&&by.hero)B.h.hp=Math.min(B.h.mx,B.h.hp+B.h.mx*.04)","if(B.M.dr&&by&&by.hero){const q=by.hr||by;if(!q.dead)q.hp=Math.min(q.mx,q.hp+q.mx*.04)}")
    s=rp(s,"filter(u=>!u.s).length<46","filter(u=>!u.s).length<(B.p2?54:46)")
    s=rp(s,"from:G.map(u=>[u.x,u.z])","from:G.map(u=>[u.x,u.z,u.id])")
    s=rp(s,"B.ev.push({t:'roar',x:h.x,d:h.dir})","B.ev.push({t:'roar',x:h.x,d:h.dir,h:h.id})")
    s=rp(s,"B.ev.push({t:'rain',x:b})","B.ev.push({t:'rain',x:b,h:h.id})");s=rp(s,"B.ev.push({t:'rage'})","B.ev.push({t:'rage',x:h.x,h:h.id})")
    s=rp(s,"hm=s?p:B.M.th,am=s?1+(p-1)*.8:B.M.ta","hm=s?p*chp(B):B.M.th,am=s?(1+(p-1)*.8)*(B.p2?1.25:1):B.M.ta");s=rp(s,"(m?1350:2700)*n*B.pw(B.wv)","(m?1350:2700)*n*B.pw(B.wv)*chp(B)")
    s=rp(s,"u.ch=1.1;","u.ch=B.p2?1.5:1.1;")
    s=rp(s,"function step(B,dt){if(B.pick)return;B.t+=dt;","function step(B,dt){if(B.pick)return;B.t+=dt;if(B.p2)step2(B,dt);")
    a=s.index(" if(h.dead){if(!B.over&&(h.rv-=dt)<=0)");b=s.index(" const A=B.u.filter(u=>!u.s&&!u.dead)");s=s[:a]+" heroT(B,dt);\n"+s[b:]
    s=rp(s,"if(!h.dead)A.push(h);","for(const q of B.hs)if(!q.dead)A.push(q);")
    s=rp(s,"if(B.mv||u.st>0||u.cd>0)continue;","if((u===h?B.mv:B.p2.mv)||u.st>0||u.cd>0)continue;")
    s=rp(s,"B.ev.push({t:'atk',id:0,big})","B.ev.push({t:'atk',id:u.id,big})");s=rp(s,"B.ev.push({t:'atk',id:0,far:1})","B.ev.push({t:'atk',id:u.id,far:1})")
    s=rp(s,"u:{s:0,at:u.at*.85","u:{s:0,hr:u,at:u.at*.85")
    s=rp(s," h.x=Math.max(.6,Math.min(LEN-1,h.x));"," for(const q of B.hs)q.x=Math.max(.6,Math.min(LEN-1,q.x));")
    s=rp(s,"else if(b==='ha')B.h.at*=1.3;","else if(b==='ha')for(const q of B.hs)q.at*=1.3;")
    return s
P2=r"""/* 两个人一起守：第二个英雄有自己的军粮、冷却和技能，兵和城门是大家的 */
const CK=['h','j','jl','cd','gcd','scd','mv'];
const as2=(B,f)=>{const a={};for(const k of CK){a[k]=B[k];B[k]=B.p2[k]}try{return f()}finally{for(const k of CK){B.p2[k]=B[k];B[k]=a[k]}}};
function mkP2(B){const o=B.o,K=HERO[o.hero2]?o.hero2:'knight',H=HERO[K],u=o.up2||{},hp=Math.round(H.hp*(1+(u.hh||0)*.12));B.ch=2.6;B.h.x=HX0+.8;const h={...B.h,id:-1,k:K,air:H.air,far:H.far||0,x:HX0-.8,z:.75,hp,mx:hp,at:H.at*(1+(u.ha||0)*.12),as:H.as,rg:H.rg,sp:H.sp};B.h.z=-.55;B.hs=[B.h,h];B.p2={h,j:40,jl:0,cd:{},gcd:0,scd:[0,0,0],mv:0}}
const chp=B=>B.p2?B.ch*(B.o.mode==='end'?1+B.wv*.07:1):1;
const solo=B=>{B.hs=[B.h];B.p2=null;B.ch=1};
function step2(B,dt){as2(B,()=>{for(const k in B.cd)if(B.cd[k]>0)B.cd[k]-=dt;for(let i=0;i<3;i++)if(B.scd[i]>0)B.scd[i]-=dt;if(B.gcd>0)B.gcd-=dt;if(!B.over)B.j=Math.min(jMax(B),B.j+jRate(B)*dt);heroT(B,dt)})}
/* 英雄走路、倒下、回来。朋友站到旁边 2 秒就能救起来 */
function heroT(B,dt){const h=B.h;if(h.iv>0)h.iv-=dt;if(h.dead){if(B.over)return;const f=B.p2&&B.hs.find(q=>q.id!==h.id);if(f&&!f.dead&&Math.abs(f.x-h.x)<1.8){if((h.rs=(h.rs||0)+dt)>=2){h.dead=0;h.hp=h.mx*.6;h.st=0;h.kx=0;h.iv=1.6;h.rs=0;h.rx=h.x;h.ep=(h.ep||0)+1;B.sv=(B.sv||0)+1;B.ev.push({t:'hero1',id:h.id,sv:1})}return}h.rs=Math.max(0,(h.rs||0)-dt*.7);if((h.rv-=dt)<=0){h.dead=0;h.hp=h.mx;h.x=h.rx=1.5;h.st=0;h.kx=0;h.ep=(h.ep||0)+1;B.ev.push({t:'hero1',id:h.id})}return}
 if(h.rm){/* 朋友那边走到哪，就跟到哪 */h.kx=0;h.st=0;const d=h.rx-h.x;h.x+=Math.abs(d)>5?d:d*Math.min(1,dt*14);h.mv=B.mv||Math.abs(d)>.12?1:0;if(B.mv)h.dir=B.mv}
 else if(h.st>0)h.st-=dt;else if(B.mv&&!B.over){h.x+=B.mv*h.sp*(h.sl>0?.6:1)*dt;h.dir=B.mv;h.mv=1}else h.mv=0;h.hp=Math.min(h.mx,h.hp+h.mx*(h.x<4?.05:.012)*dt)}
/* 每人选一个加强，两个都有效 */
function boon2(B,a,b){for(const i of[a,b])boonX(B,B.ch3[i][0]);for(const h of B.hs){if(h.dead){h.dead=0;h.hp=h.mx*.6;h.rx=h.x;h.ep=(h.ep||0)+1;B.ev.push({t:'hero1',id:h.id})}h.hp=Math.min(h.mx,h.hp+h.mx*.4)}B.pick=0;B.ch3=null}
"""

def view(s,rp):
    s=rp(s,"B.j=jMax(B)*.8;B.gap=3.5}","B.j=jMax(B)*.8;B.gap=3.5;if(B.p2){B.p2.jl=c.jl;B.p2.j=B.j}}")
    s=rp(s,"const by=id=>id===0?B.h:B.u.find(u=>u.id===id);","const by=id=>id<1?B.hs.find(h=>h.id===id):B.u.find(u=>u.id===id);")
    s=rp(s,"if(e.id===0){u.bg=e.big;","if(u.hero){u.bg=e.big;")
    s=rp(s,"$('spk').textContent=B.sw","sayH=by(e.h)||B.h;$('spk').textContent=B.sw")
    s=rp(s,"pr(B.h.x,3.1,0);const e=$('spk')","pr((sayH||B.h).x,3.1,0);const e=$('spk')")
    s=rp(s,"let stk=[],V_={}","let sayH=null,stk=[],V_={}")
    s=rp(s,"ring(B.h.x,0,6,0xff5a3a,.6);num(B.h.x,3,0,","ring(e.x,0,6,0xff5a3a,.6);num(e.x,3,0,")
    s=rp(s,"warnR={x:e.x,r:e.r,t:0}","warnR={x:e.x,r:e.r,t:0,d:CO?CO.host?1.5:1.3:1.1}");s=rp(s,"const k=warnR.t/1.1;","const k=warnR.t/warnR.d;")
    s=rp(s,"if(B.cp&&mode!=='swap')S.cp=","if(B.cp&&mode!=='swap'&&!CO)S.cp=")
    s=rp(s,"else if(t==='hero0'){","else if(t==='hero0'&&CO){const h=by(e.id);FX.lose();shk=.4;if(h){puff(h.x,1,0,20,chip('h_'));if(h===B.h)buz([60,40,60])}}else if(t==='hero1'&&CO){const h=by(e.id);if(h){ring(h.x,0,3,e.sv?0x8aff7a:0xfff0a0,.5);puff(h.x,1,0,18,[0x8aff7a,0xffffff,0xf2c14e],3,5);if(e.sv){num(h.x,3,0,'救回来了！','#8aff7a',26);FX.rage()}else FX.ok()}}else if(t==='hero0'){")
    s=rp(s,"for(const u of B.u.concat(B.h)){if(u.dead||u.boss)continue;","if(CO)coOver(sc);for(const u of B.u.concat(B.hs)){if(u.dead||u.boss)continue;")
    s=rp(s,"tx=B.h.dead?3:","tx=B.h.dead?CO?B.h.x:3:")
    s=rp(s,"const[x,y]=pr(u.x,vz(u)*(h?2.5:2.3)+(u.D&&u.D.fly?1.3:0),u.z);if(x<-40","let[x,y]=pr(u.x,vz(u)*(h?2.5:2.3)+(u.D&&u.D.fly?1.3:0),h?0:u.z);if(h&&u!==B.h&&!B.h.dead&&Math.abs(u.x-B.h.x)<1.9)y-=24*sc;if(x<-40")
    s=rp(s,"ox.fillStyle=h?'#5fe06a'","const pl=h&&u!==B.h,nm=pl?CO?CO.sn:'':'你';ox.fillStyle=pl?'#5ab8ff':h?'#5fe06a'")
    s=rp(s,"ox.fillStyle='#fff';ox.strokeText('你',x,y-6*sc);ox.fillText('你',x,y-6*sc)","ox.fillStyle=pl?'#bfe2ff':'#fff';ox.strokeText(nm,x,y-6*sc);ox.fillText(nm,x,y-6*sc)")
    s=rp(s,"if(!B.h.dead)D_(X(B.h.x)","for(const q of B.hs)if(q!==B.h)D_(X(q.x),q.dead?'#c8301c':'#3a8ae0');if(!B.h.dead)D_(X(B.h.x)")
    s=rp(s,"let dt=raw;if(slow>0)","let dt=raw;if(CO)slow=0;if(slow>0)")
    s=rp(s,"acc_+=dt;let n=0;","acc_+=dt;if(CO&&coF(raw))acc_=0;let n=0;")
    s=rp(s,"step(B,1/60);evs();","step(B,1/60);if(CO)coN();evs();")
    s=rp(s,"drawU(B.h,dt);if(B.over&&!ended","for(const h of B.hs)drawU(h,dt);if(CO)coDraw(dt);if(B.over&&!ended")
    s=rp(s,"if(st==='play'&&!paused&&!(B&&B.over))pause()","if(st==='play'&&!paused&&!CO&&!(B&&B.over))pause()")
    s=rp(s,"function pause(){","function pause(){if(CO){coMenu();return}")
    s=rp(s,"if(!call(B,k))nope","if(!(CO&&!CO.host?coA('c',k):call(B,k)))nope");s=rp(s,"if(!skill(B,i))nope","if(!(CO&&!CO.host?coA('s',i):skill(B,i)))nope")
    s=rp(s,"if(!giant(B))nope","if(!(CO&&!CO.host?coA('g'):giant(B)))nope");s=rp(s,"if(!juice(B))nope","if(!(CO&&!CO.host?coA('j'):juice(B)))nope")
    s=rp(s,"$('dn').hidden=!h.dead;if(h.dead)tx(","if(CO){coDn();return}$('dn').hidden=!h.dead;if(h.dead)tx(")
    s=rp(s,"team:(sw?S.tz:S.tm).slice(),ct});","team:(sw?S.tz:S.tm).slice(),ct,...(CO?CO.o:{})});")
    s=rp(s,"!lvN&&!S.tut?0:-1","!lvN&&!S.tut&&!CO?0:-1")
    s=rp(s,"function pickUI(){","function pickUI(){if(CO)return coPick();");s=rp(s,"function choose(i){","function choose(i){if(CO)return coCh(i);")
    s=rp(s,"function finish(){","function finish(){if(CO)return coEnd();")
    s=rp(s,"/* ---------- 开始 ---------- */",open('app-tools/coop.js',encoding='utf-8').read()+"\n/* ---------- 开始 ---------- */\n$('bco').onclick=coUI;")
    s=rp(s,'<button id="bsw"></button></div>','<button id="bsw"></button></div><button id="bco"><i></i><span>两人守城<small>找好友一起守，倒下了互相救</small></span></button>')
    s=rp(s,'<div class="ov" id="gmv" hidden><div></div></div>','<div class="ov" id="gmv" hidden><div></div></div><div class="ov" id="du" hidden><div></div></div><div id="cow" hidden></div>')
    s=rp(s,"+L('电脑按键'","+L('两个人一起守',[['shield','首页按<b>两人守城</b>，找一个好友，一人一个英雄'],['heart','朋友倒下了，站到他旁边 2 秒就能救起来'],['food','军粮各用各的，城门是一起的。敌人也会比较强']])+L('电脑按键'")
    s=rp(s,"window.G={get B(){return B},","window.G={get CO(){return CO},coUI,coJoin,coOff,scene,KY,doCall,doSk,doG,doJ,get B(){return B},")
    s=rp(s,"$('splash').hidden=true;window.GLB=1","$('splash').hidden=true;window.GLB=1;{const v=new URLSearchParams(location.search).get('vs');if(v&&/^[\\w-]{1,128}$/.test(v)){history.replaceState(0,'',location.pathname);if(!Acct.user||v!==Acct.user.uid)coJoin(v)}}")
    s=rp(s,"/*F2*/","/*F2*/\n"+CSS)
    return s
CSS=r"""#bco{pointer-events:auto;display:flex;align-items:center;justify-content:center;gap:12px;width:min(390px,100%);margin-top:12px;padding:8px 12px;color:#ffeec8;font-size:19px;background:linear-gradient(#a8742a,#5e3a10);border:2.5px solid #f0c050!important;border-radius:9px;box-shadow:0 5px 0 #24140a;text-shadow:0 1px 2px #000;font-family:"Songti SC","STSong","Noto Serif CJK SC","Noto Serif SC",serif}#bco small{display:block;font:800 12.5px/1.3 system-ui,"PingFang SC","Noto Sans CJK SC",sans-serif;color:#f8e2b0}#bco i{width:44px;height:36px;flex:none;background:url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 36"><g stroke="%232b1c10" stroke-width="1.6"><path d="M3 5l11-3 11 3v11c0 9-5 14-11 18C8 30 3 25 3 16z" fill="%23c8402c"/><path d="M19 5l11-3 11 3v11c0 9-5 14-11 18-6-4-11-9-11-18z" fill="%235a8ad0"/></g><path d="M14 7v20M8 14h12M30 7v20M24 14h12" stroke="%23ffe9b0" stroke-width="3"/></svg>') center/contain no-repeat}#bco:active{transform:translateY(3px)}
#cow{position:absolute;left:50%;top:30%;transform:translateX(-50%);background:rgba(24,15,8,.92);border:1.5px solid #f0c050;border-radius:7px;color:#f6e6c0;padding:10px 18px;font-size:16px;white-space:nowrap;z-index:30}
.cm{text-align:center;margin:8px 0 12px!important}.cf{display:grid;grid-template-columns:52px 1fr auto;gap:11px;align-items:center;background:var(--pa2);border:2px solid #b8965a;border-radius:8px;padding:8px;margin-top:8px}.cf i{width:48px;height:48px;border-radius:50%;background:center/cover;border:3px solid #8a7a62;filter:saturate(.4)}.cf i.on{border-color:#4f9a2a;filter:none}.cf b{display:block;font-size:17px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.cf div{min-width:0}.cf small{color:#6a4a20}.cf button{background:linear-gradient(#c8402c,#7c160e);color:#ffeec8;border:2px solid #e0b050!important;border-radius:8px;padding:11px 14px;font-size:15px}.cf button:disabled{filter:saturate(.3)}
.cr{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center;margin-top:8px}.cr u{text-decoration:none;font-size:26px;color:var(--rd)}.cr>div{display:grid;justify-items:center;gap:2px;background:var(--pa2);border:3px solid #b8965a;border-radius:9px;padding:9px 6px;min-width:0}.cr>div.ok{border-color:#4f9a2a;background:#eef6cc}.cr img,.cr i{width:84px;height:84px;border-radius:8px;border:2px solid var(--wd);object-fit:cover;background:#8a6a34 center/cover}.cr i{opacity:.55}.cr b{max-width:100%;font-size:16.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.cr span{font-size:13px;min-height:17px;color:#6a4a20}.cr em{font-style:normal;font-size:13px;color:var(--rd)}.cr .ok em{color:#3c6a20}
.cl{display:flex;gap:8px;align-items:stretch;margin-top:10px}.cl button{width:52px;flex:none;background:var(--wd);color:#f6e2b4;border:2px solid #b08a48!important;border-radius:8px;font-size:19px}.cl button:disabled{opacity:.35}.cl p{flex:1;text-align:center;background:#d9bf86;border-radius:8px;padding:8px 4px;min-height:58px;display:grid;align-content:center}.cl b{font-size:18px;display:block}.cl small{font-size:13px;color:#5a3a14}.c2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.c2 .hm{font-size:14.5px;padding:11px 4px}#du .rdb{margin:12px auto 4px}
.cop{text-align:center;color:#5a3a14}.bs u{display:block;text-decoration:none;font-size:12.5px;color:#fff;background:#3c6a20;border-radius:6px;margin-top:5px;padding:2px 4px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.bs .his u{background:#2f66a8}.bs .me{border-color:#4f9a2a!important}.bs .his{border-color:#3a7ac8!important}.bs button:disabled:not(.me):not(.his){opacity:.45}
@media (orientation:landscape) and (max-height:480px){#bco{width:190px;margin:0;font-size:16px;padding:6px 8px;gap:7px}#bco small{display:none}#bco i{width:32px;height:28px}#du>div{width:min(760px,100%)}.cr{grid-template-columns:1fr auto 1fr}.cr>div{grid-template-columns:62px 1fr;column-gap:9px;justify-items:start;padding:6px}.cr img,.cr i{width:58px;height:58px;grid-row:1/4}.cl{margin-top:7px}.cl p{min-height:46px;padding:4px}#dn{top:17%;padding:6px 14px;font-size:14px}#du .rdb{padding:8px;margin:8px auto 2px}.c2{width:min(520px,100%);margin:0 auto}.c2 .hm{padding:7px;margin-top:5px}}
@media (orientation:portrait) and (max-width:384px){#mv{gap:7px}#mv button{width:62px;height:66px}#sk button{width:56px;height:56px}#sk{gap:6px}#dock{gap:8px;padding-left:8px;padding-right:8px}}
"""
