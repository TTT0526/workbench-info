/* ---------- 规则和物理：不碰画面，电脑自己就能跑很多局来调 ----------
   往前是 s（画面里的 -z），x 是左右，y 是高。长度单位是米。 */
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),H=Math.hypot;
export const G=23,RUN=6.6,JV=8.6,WATER=-2.4,BR=1.15;
/* 地面：一块块的板子。y0→y1 是从头到尾的高度，br 是会掉的桥 */
export const LANE=[-3.7,0,3.7];
export const FL=[
 {n:'start',x:0,w:13,s0:-3,s1:11,y0:0,y1:0},
 {n:'hill',x:0,w:10,s0:11,s1:35,y0:0,y1:7},
 {n:'top',x:0,w:13,s0:35,s1:45,y0:7,y1:7},
 ...LANE.map((x,i)=>({n:'br'+i,x,w:2.3,s0:45,s1:65,y0:7,y1:7,br:1})),
 {n:'btn',x:0,w:12,s0:65,s1:75,y0:7,y1:7},
 {n:'low',x:0,w:10,s0:80.5,s1:105,y0:3,y1:3},
 {n:'fin',x:0,s:113,r:8.6,y0:3,y1:3},
 {n:'last',x:0,w:4.4,s0:121,s1:131,y0:3,y1:3},
 {n:'end',x:0,w:11,s0:131,s1:141,y0:3,y1:3}];
export const PANS=[{s:51,p:0},{s:59,p:1.9}],PIV=8.4,PL=7.1,BAR={s:94,L:4.7,h:.75},BTN={x:4.1,s:69.5,r:1.05},TRA={s0:72.9,s1:75,vy:13},GO0={x:0,s:113},BSK={x:0,s:136.5};
const CP=[1,37,67,84,107,124];
export const WHO={gary:{n:'你',sp:1,pw:1,ag:.7},dave:{n:'Dave',sp:.98,pw:1.12,ag:.95},granny:{n:'老奶奶',sp:.95,pw:1.2,ag:.7},cat:{n:'小猫',sp:1.03,pw:.86,ag:.55}};
export function hAt(W,x,s,y=99){let b=-1e9;for(const f of FL){let h;if(f.r){if(H(x-f.x,s-f.s)>f.r)continue;h=f.y0}else{if(s<f.s0||s>f.s1||Math.abs(x-f.x)>f.w/2)continue;if(f.br&&W.drop>0)continue;h=f.y0+(f.y1-f.y0)*(s-f.s0)/(f.s1-f.s0)}if(h<=y+.65&&h>b)b=h}return b}
export const panX=(W,p)=>{const a=1.12*Math.sin(W.t*1.75+p.p);return[Math.sin(a)*PL,7+PIV-Math.cos(a)*PL,Math.cos(W.t*1.75+p.p)]};
export const barA=W=>W.t*1.35;
export function mkW(ks=['gary','dave','granny','cat'],me=0){return{t:0,ev:[],drop:0,bcd:0,balls:[],bt:.4,gold:{x:GO0.x,s:GO0.s,y:3.9,vx:0,vs:0,vy:0,by:null,cd:0},win:null,P:ks.map((k,i)=>({k,i,me:i===me,x:[-3.3,-1.1,1.1,3.3][i],s:1+(i%2)*.4,y:0,vx:0,vs:0,vy:0,a:0,ix:0,is:0,jp:0,act:0,st:0,inv:0,cd:0,lun:0,hold:null,held:null,hT:0,dead:0,cp:0,sq:0,tum:0,spin:0,best:0,hits:0,kos:0,falls:0,last:null,lT:0,ln:i%3,th:0,wait:0,mind:0,gr:1}))}}
const E=(W,k,o)=>W.ev.push({k,...o});
/* 被打飞：谁干的都记着，掉海里才算账 */
export function launch(W,q,vx,vs,vy,by,st=1){if(q.dead>0||q.inv>0)return 0;if(q.held){q.held.hold=null;q.held=null}if(q.hold){const h=q.hold;q.hold=null;h.held=null;h.st=.5;h.vy=3}q.vx=vx;q.vs=vs;q.vy=vy;q.st=st;q.tum=st;q.gr=0;q.spin=(Math.random()<.5?-1:1)*(6+H(vx,vs)*.7);if(by&&by!==q){q.last=by;q.lT=W.t;by.hits++}if(W.gold.by===q){W.gold.by=null;W.gold.cd=.55;W.gold.vx=vx*.45+(Math.random()-.5)*4;W.gold.vs=vs*.45;W.gold.vy=7;E(W,'dropG',{q,by})}return 1}
const near=(W,p)=>{let b=null,d0=1.95;for(const q of W.P){if(q===p||q.dead>0||q.held)continue;const d=H(q.x-p.x,q.s-p.s);if(d<d0&&Math.abs(q.y-p.y)<1.2){d0=d;b=q}}return b};
export function can(W,p){if(p.hold)return'throw';const q=near(W,p);return q&&q.st>.12&&q.gr&&H(q.x-p.x,q.s-p.s)<1.75?'lift':'push'}
function act(W,p){if(p.held){p.held.hT-=.45;E(W,'wig',{p});return}if(p.st>0||p.dead>0)return;
 if(p.hold){const q=p.hold;p.hold=null;q.held=null;q.y=p.y+1.6;const v=11.5*WHO[p.k].pw;launch(W,q,Math.sin(p.a)*v,Math.cos(p.a)*v,6.2,p,1.25);q.inv=0;p.cd=.5;E(W,'throw',{p,q});return}
 if(p.cd>0||W.gold.by===p)return;
 if(can(W,p)==='lift'){const q=near(W,p);p.hold=q;q.held=p;q.st=0;q.tum=0;p.hT=2.6;if(W.gold.by===q){W.gold.by=null;W.gold.cd=.4;W.gold.vy=6}E(W,'lift',{p,q});return}
 p.lun=.2;p.cd=.72;p.hitS=0;p.vx=Math.sin(p.a)*10.5;p.vs=Math.cos(p.a)*10.5;E(W,'swing',{p})}
function stepP(W,p,dt){const w=WHO[p.k];p.cd-=dt;p.inv-=dt;
 if(p.dead>0){p.dead-=dt;if(p.dead<=0){const c=CP[p.cp];p.x=(Math.random()-.5)*4;p.s=c;p.y=hAt(W,p.x,c)+7;p.vx=p.vs=0;p.vy=-2;p.st=0;p.tum=0;p.inv=1.4;p.gr=0;p.a=0;E(W,'back',{p})}return}
 if(p.held){const o=p.held;p.x=o.x;p.s=o.s;p.y=o.y+1.62;p.a=o.a+1.57;p.vx=p.vs=p.vy=0;o.hT-=dt;if(p.jp||p.act){p.jp=p.act=0;o.hT-=.4;E(W,'wig',{p})}if(o.hT<=0){o.hold=null;p.held=null;launch(W,o,-Math.sin(o.a)*5,-Math.cos(o.a)*5,3,null,.6);p.vy=5;p.s+=.6;p.inv=.4;E(W,'free',{p,o})}return}
 if(p.act){p.act=0;act(W,p)}
 const m=Math.min(1,H(p.ix,p.is)),h0=hAt(W,p.x,p.s,p.y);
 /* 斜坡的方向：被撞倒时会顺着滑 */const gs=h0>-99?(hAt(W,p.x,p.s+.4,p.y+.4)-hAt(W,p.x,p.s-.4,p.y+.4))/.8:0,gr=Math.abs(gs)<2?gs:0;
 if(p.st>0){p.st-=dt;p.tum=p.st;if(p.gr){const f=Math.exp(-dt*(Math.abs(gr)>.1?.5:2.6));p.vx*=f;p.vs*=f;p.vs-=gr*G*.62*dt}if(p.st<=0){if(!p.gr)p.st=.05;else p.inv=Math.max(p.inv,p.me?.9:.45)}}
 else if(p.lun>0){p.lun-=dt}
 else{const sp=RUN*w.sp*(p.rb||1)*(W.gold.by===p?.74:p.hold?.66:1)*(gr>.1?.86:1),k=1-Math.exp(-dt*(p.gr?m>.1?11:15:3.2));const l=m>.05?m/H(p.ix,p.is):0;p.vx+=(p.ix*l*sp-p.vx)*k;p.vs+=(p.is*l*sp-p.vs)*k;if(m>.12){let d=Math.atan2(p.ix,p.is)-p.a;d=Math.atan2(Math.sin(d),Math.cos(d));p.a+=d*Math.min(1,dt*13)}
  if(p.jp&&p.gr){p.vy=JV;p.gr=0;E(W,'jump',{p})}p.jp=0}
 p.vy-=G*dt;let nx=p.x+p.vx*dt,ns=p.s+p.vs*dt;const n=hAt(W,nx,ns);/* 前面是比自己高的墙 */if(n>p.y+.65){const a=hAt(W,nx,p.s),b=hAt(W,p.x,ns);if(!(a>p.y+.65))ns=p.s;else if(!(b>p.y+.65))nx=p.x;else{nx=p.x;ns=p.s}p.vs*=.5}
 p.x=nx;p.s=ns;p.y+=p.vy*dt;const h=hAt(W,p.x,p.s,p.y-p.vy*dt+.05);if(p.y<=h&&p.vy<=.01+Math.max(0,gr*p.vs)+.6||p.gr&&h>-99&&p.y-h<.35&&p.vy<=0){if(!p.gr){const v=-p.vy;E(W,'land',{p,v});if(p.st>0&&v>5){p.vy=v*.36;p.y=h;p.gr=0}else{p.y=h;p.vy=0;p.gr=1}}else{p.y=h;p.vy=0}}else p.gr=0;
 if(p.gr&&p.s>TRA.s0&&p.s<TRA.s1&&p.y>6){p.vy=TRA.vy;p.gr=0;p.vs=Math.max(p.vs,7.6);E(W,'boing',{p})}
 if(p.y<WATER){p.dead=1.25;p.falls++;p.best=Math.max(p.best,p.s);const by=p.last&&W.t-p.lT<5?p.last:null;if(by)by.kos++;if(W.gold.by===p)gReset(W);if(p.hold){const q=p.hold;p.hold=null;q.held=null}p.last=null;E(W,'splash',{p,by});return}
 if(p.gr)for(let i=CP.length-1;i>p.cp;i--)if(p.s>=CP[i]){p.cp=Math.min(i,W.fin?4:9);break}p.best=Math.max(p.best,p.s);
 /* 踩机关：桥板整排掉下去 */if(p.gr&&W.bcd<=0&&H(p.x-BTN.x,p.s-BTN.s)<BTN.r){W.drop=2.6;W.bcd=8;const v=W.P.filter(q=>q!==p&&q.dead<=0&&q.s>45&&q.s<65);for(const q of v){q.last=p;q.lT=W.t;q.gr=0}E(W,'btn',{p,n:v.length})}}
function pairs(W){const P=W.P;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){const a=P[i],b=P[j];if(a.dead>0||b.dead>0||a.held||b.held)continue;const dx=b.x-a.x,ds=b.s-a.s,d=H(dx,ds)||.01,dy=Math.abs(a.y-b.y);
  for(const[p,q,q1]of[[a,b,1],[b,a,-1]])if(p.lun>0&&!p.hitS&&d<1.55&&dy<1.3&&(dx*q1*Math.sin(p.a)+ds*q1*Math.cos(p.a))/d>.35){if(launch(W,q,Math.sin(p.a)*9.4*WHO[p.k].pw,Math.cos(p.a)*9.4*WHO[p.k].pw,4.6,p,1)){p.hitS=1;p.lun=0;p.vx*=.2;p.vs*=.2;E(W,'hit',{p,q})}}
  if(d<.92&&dy<1.4){const u=dx/d,v=ds/d,o=(.92-d)/2;a.x-=u*o;a.s-=v*o;b.x+=u*o;b.s+=v*o;/* 翻滚的人撞到别人，像保龄球 */for(const[p,q]of[[a,b],[b,a]])if(p.st>.1&&H(p.vx,p.vs)>4.6&&q.st<=0&&q.inv<=0){if(launch(W,q,p.vx*.85,p.vs*.85,4,p.last&&W.t-p.lT<3?p.last:p,.8)){p.vx*=.6;p.vs*=.6;E(W,'chain',{p,q})}}}}}
export function addBall(W,x,s,vx=0,vs=0){const b={x,s,y:hAt(W,x,s)+BR,vx,vs,vy:0,r:BR,t:0,id:W.bi=(W.bi||0)+1,rx:0,rs:0,by:null};W.balls.push(b);return b}
function stepB(W,dt){W.bt-=dt;if(W.bt<=0&&W.balls.length<7){W.bt=2.1+Math.random()*1.3;const idle=W.balls.filter(b=>b.s>35).length;if(W.P.some(p=>p.s<36&&p.dead<=0)&&Math.random()<.72)addBall(W,(Math.random()-.5)*7.6,36.4,(Math.random()-.5)*1.6,-3);else if(idle<2)addBall(W,(Math.random()<.5?-1:1)*(2.2+Math.random()*2.6),38+Math.random()*2)}
 for(const b of W.balls){b.t+=dt;const h=hAt(W,b.x,b.s,b.y-b.r+.7);b.vy-=G*dt;b.x+=b.vx*dt;b.s+=b.vs*dt;b.y+=b.vy*dt;b.rx+=b.vs/b.r*dt;b.rs+=b.vx/b.r*dt;if(h>-99&&b.y-b.r<=h+.02){b.y=h+b.r;if(b.vy<-4){b.vy*=-.32;E(W,'bump',{b})}else b.vy=0;const g=(hAt(W,b.x,b.s+.4,b.y)-hAt(W,b.x,b.s-.4,b.y))/.8;if(Math.abs(g)<2)b.vs-=g*G*.7*dt;const f=Math.exp(-dt*.32);b.vx*=f;b.vs*=f}
  for(const p of W.P){if(p.dead>0||p.held||p.y>b.y+b.r*.9||p.y+1.5<b.y-b.r)continue;const dx=p.x-b.x,ds=p.s-b.s,d=H(dx,ds)||.01,R=b.r+.36;if(d>R)continue;const u=dx/d,v=ds/d,rel=(b.vx-p.vx)*u+(b.vs-p.vs)*v,bs=b.vx*u+b.vs*v;if(bs>3.3&&rel>3.3&&p.inv<=0&&p.st<=0){if(launch(W,p,b.vx*1.02+u*2.4,b.vs*1.02+v*1.4,5.2,b.by,1.2)){b.vx*=.82;b.vs*=.82;E(W,'roll',{p,b})}}else{const o=R-d;p.x+=u*o*.35;p.s+=v*o*.35;b.x-=u*o*.65;b.s-=v*o*.65;/* 用身体顶着推 */const push=Math.max(0,-(p.vx*u+p.vs*v));const k=p.lun>0?8.2:push*1.02;if(k>-(b.vx*u+b.vs*v)&&p.st<=0){const c=-(b.vx*u+b.vs*v);b.vx-=u*(k-c)*(p.lun>0?1:.3);b.vs-=v*(k-c)*(p.lun>0?1:.3);b.by=p;p.psh=.12;if(p.lun>0){p.lun=0;p.vx*=.3;p.vs*=.3;E(W,'kickB',{p,b})}}}}
  for(const c of W.balls)if(c.id>b.id){const dx=c.x-b.x,ds=c.s-b.s,d=H(dx,ds)||.01,o=b.r+c.r-d;if(o>0&&Math.abs(b.y-c.y)<2){const u=dx/d,v=ds/d;b.x-=u*o/2;b.s-=v*o/2;c.x+=u*o/2;c.s+=v*o/2;const k=(b.vx-c.vx)*u+(b.vs-c.vs)*v;if(k>0){b.vx-=u*k*.9;b.vs-=v*k*.9;c.vx+=u*k*.9;c.vs+=v*k*.9;c.by=c.by||b.by}}}
  if(b.y<WATER-.6){b.off=1;E(W,'bsplash',{b})}if(b.t>34)b.off=1}W.balls=W.balls.filter(b=>!b.off)}
function gReset(W){const g=W.gold;g.by=null;g.x=GO0.x;g.s=GO0.s;g.y=9;g.vx=g.vs=0;g.vy=0;g.cd=.3;E(W,'greset',{})}
function stepG(W,dt){const g=W.gold;g.cd-=dt;if(g.by){const p=g.by;g.x=p.x;g.s=p.s;g.y=p.y+2.05;if(p.gr&&H(p.x-BSK.x,p.s-BSK.s)<1.7){W.win=p;E(W,'win',{p})}return}g.vy-=G*dt;g.x+=g.vx*dt;g.s+=g.vs*dt;g.y+=g.vy*dt;const h=hAt(W,g.x,g.s,g.y);if(g.y<h+.45){g.y=h+.45;g.vy=g.vy<-3?-g.vy*.45:0;g.vx*=.9;g.vs*=.9}if(g.y<WATER||g.s<105)gReset(W);if(g.cd<=0)for(const p of W.P)if(p.dead<=0&&p.st<=0&&!p.held&&!p.hold&&H(p.x-g.x,p.s-g.s)<1.15&&Math.abs(p.y+.6-g.y)<1.5){g.by=p;const first=!W.fin;E(W,'gget',{p,first});if(first){W.fin=1;let i=0;for(const q of W.P)if(q!==p){if(q.held){q.held.hold=null;q.held=null}if(q.hold){q.hold.held=null;q.hold=null}q.dead=0;q.st=0;q.tum=0;q.x=[-3.4,3.4,0][i];q.s=[119.2,119.2,122.6][i];q.y=9.5+i*1.6;q.vx=q.vs=0;q.vy=0;q.gr=0;q.inv=.7;q.cp=4;q.a=Math.PI;q.best=Math.max(q.best,113);q.cd=.4;i++}}break}}
/* ---------- 电脑：每个人脾气不一样，但都会犯错 ---------- */
function brain(W,p,dt){const w=WHO[p.k],me=W.P.find(q=>q.me),g=W.gold;p.ix=p.is=0;if(p.dead>0)return;if(p.held){if(Math.random()<dt*4)p.act=1;return}if(p.st>0)return;
 /* 不会一路甩开玩家，也不会永远追不上 */const lead=p.best-(me?me.best:p.best);p.rb=lead>9?.8:lead>4?.92:lead<-14?1.1:lead<-6?1.04:1;
 p.th-=dt;if(p.th<=0){p.th=.35+Math.random()*.5;p.wob=(Math.random()-.5)*2.4;if(p.s<43)p.ln=[0,1,2].sort((a,b)=>Math.abs(LANE[a]-p.x)*(.5+Math.random())-Math.abs(LANE[b]-p.x)*(.5+Math.random()))[0]}
 let tx=p.wob||0,ts=p.s+6,go=1;
 if(p.hold){/* 举着人：找最近的边丢出去 */const e=p.x>=0?1:-1;tx=p.x+e*4;ts=p.s+1;if(p.hT<1.7+Math.random()*.3||hAt(W,p.x+e*2.2,p.s)<-99)p.act=1}
 else if(p.s<36){for(const b of W.balls){const f=b.s-p.s;if(f>-.5&&f<8&&b.vs<-1&&Math.abs(b.x-p.x)<2&&Math.random()<.9){tx=p.x+(p.x-b.x>=0?1:-1)*3;if(Math.abs(tx)>4.2)tx=p.x-(p.x-b.x>=0?1:-1)*4;if(f<2.6&&p.gr&&Math.random()<dt*2)p.jp=1}}}
 else if(p.s<45){/* 山顶有大橘子，后面有人就推下去 */const b=W.balls.find(b=>b.s>35.5&&Math.abs(b.vs)<2&&H(b.x-p.x,b.s-p.s)<5),t=W.P.find(q=>q!==p&&q.dead<=0&&q.s>14&&q.s<34);if(b&&t&&p.mind!==-1&&Math.random()<.985){const a=Math.atan2(t.x-b.x,t.s-b.s),bx=b.x-Math.sin(a)*1.75,bs=b.s-Math.cos(a)*1.75;if(H(p.x-bx,p.s-bs)>.6&&(p.s<b.s-.2||H(p.x-bx,p.s-bs)>1)){tx=bx+(p.s<b.s?(p.x>b.x?1.4:-1.4):0);ts=bs;}else{tx=b.x;ts=b.s;if(H(b.x-p.x,b.s-p.s)<1.9){p.a=Math.atan2(b.x-p.x,b.s-p.s);p.act=1;p.mind=-1}}}else{tx=LANE[p.ln];ts=p.s<43.2||Math.abs(p.x-tx)<.5?p.s+3:p.s}}
 else if(p.s<66){tx=LANE[p.ln];if(W.drop>0&&p.s<46){go=0}const q=PANS.find(q=>q.s-p.s>.9&&q.s-p.s<3.6);if(q){const T=(q.s-p.s)/RUN,f=panX({t:W.t+T},q);if(Math.abs(f[0]-p.x)<2&&p.i*7%10/10+Math.sin(W.t*.7+p.i)*.25<.86)go=0}}
 else if(p.s<75){p.mind=p.mind===-1?0:p.mind;const v=W.P.filter(q=>q!==p&&q.dead<=0&&q.s>47&&q.s<64).length;if(v&&W.bcd<=0&&w.ag>.5&&p.s<72){tx=BTN.x;ts=BTN.s}else ts=p.s+5}
 else if(p.s<104){tx=(p.i-1.5)*1.4;const a=barA(W),dx=p.x,ds=p.s-BAR.s,r=H(dx,ds);if(r<BAR.L+.6){for(const o of[0,Math.PI]){let d=Math.atan2(dx,ds)-(a+o);d=Math.atan2(Math.sin(d),Math.cos(d));if(d>0&&d<.62&&p.gr&&Math.random()<.4)p.jp=1}}}
 if(p.s>=100||g.by===p||W.fin){if(g.by===p){tx=p.s<120&&Math.abs(p.x)>1.4?0:BSK.x;ts=p.s<119&&Math.abs(p.x)>1.4?Math.max(p.s,117):BSK.s;const q=W.P.find(q=>q!==p&&q.dead<=0&&q.s>p.s-4&&H(q.x-p.x,q.s-p.s)<3);if(q&&p.s<118)tx+=(p.x-q.x)*.8}else{const o=g.by||g,lead=g.by?.32:0;tx=o.x+(o.vx||0)*lead;ts=o.s+(o.vs||0)*lead;if(g.by&&p.s>g.by.s+3.5&&p.cd>0)ts=g.by.s+3;if(g.by&&Math.abs(p.x)>1.7&&ts>120&&p.s<120)tx=0}}
 /* 旁边有人就想坑一下 */if(p.cd<=0&&!p.hold&&g.by!==p){const q=near(W,p);if(q){const d=H(q.x-p.x,q.s-p.s),edge=hAt(W,q.x+(q.x-p.x)/d*3,q.s+(q.s-p.s)/d*3)<-99;const want=q.st>.12&&q.gr?5:(g.by===q?6:edge?2.6:.8)*w.ag;if(d<1.75&&q.inv<=0&&W.t>3&&Math.random()<dt*want){p.a=Math.atan2(q.x-p.x,q.s-p.s);p.act=1}}}
 if(go){const dx=tx-p.x,ds=ts-p.s,l=H(dx,ds)||1;p.ix=dx/l;p.is=ds/l;if(l<.3)p.ix=p.is=0;/* 走空了会缩回来 */if(p.gr&&!p.hold&&p.s<72&&hAt(W,p.x+p.ix*.9,p.s+p.is*.9)<-99){p.ix=-Math.sign(p.x-(p.s>44&&p.s<66?LANE[p.ln]:0))*.8;p.is=.1}}}
export function step(W,dt){W.t+=dt;if(W.win)return;W.drop-=dt;W.bcd-=dt;for(const p of W.P){if(!p.me||p.bot)brain(W,p,dt);p.psh=(p.psh||0)-dt;stepP(W,p,dt)}pairs(W);
 for(const q of PANS){const[x,y,v]=panX(W,q);for(const p of W.P)if(p.dead<=0&&!p.held&&p.inv<=0&&Math.abs(p.s-q.s)<.85&&H(p.x-x,p.y+.8-y)<1.55&&p.st<.7){if(launch(W,p,Math.sign(v)*11,2,5.5,null,1.2))E(W,'pan',{p,x,y,s:q.s})}}
 const a=barA(W),c=Math.cos(a),n=Math.sin(a);for(const p of W.P){if(p.dead>0||p.held||p.inv>0||p.st>0||p.y>3+BAR.h+.12||p.y<2)continue;const dx=p.x,ds=p.s-BAR.s,al=dx*n+ds*c,pe=dx*c-ds*n;if(Math.abs(al)<BAR.L&&Math.abs(pe)<.42){const e=al>0?1:-1;if(launch(W,p,c*e*9,-n*e*9,5,null,1))E(W,'bar',{p})}}
 stepB(W,dt);stepG(W,dt)}
