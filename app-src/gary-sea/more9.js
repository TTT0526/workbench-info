/* ---------- 过场：上下黑边、字幕、专门的配乐，用游戏画面现场演 ---------- */
let CINE=0,SCO=null;
/* 配乐：心情, 秒数, 音效 [[第几秒, 名字]] */
const scoreP=(m,d=8,fx=[])=>{try{if(!m){CINE=0;SCO&&SCO.stop();return}CINE=1;if(MUTE)return;ac();if(!mGain||!AC)return;SCO=SCO||makeScore(AC,mGain);SCO.play(m,d,fx)}catch(e){CINE=0}};
const bars=o=>document.body.classList.toggle('cine',!!o);
/* L：[[秒数, 字幕, 镜头(k,t), 一进来要做的事], …] */
function cineGo(o,f){let i=0,t=0,end=0,all=0;const L=o.L,D_=o.L.reduce((a,l)=>a+l[0],0),x0=P.x,z0=P.z,fin=()=>{if(end)return;end=1;fade(()=>{bars(0);scoreP(0);ACT.pos=[x0,z0];actExit();f()})},en=()=>{t=0;const l=L[i];capT(l[1]||'',1);l[3]&&l[3]()};
 ACT={k:'cine',own:1,safe:1,pos:[x0,z0],sky:o.sky,cam(dt){const l=L[Math.min(i,L.length-1)];l[2](cl(t/l[0],0,1),t,dt)},step(dt){t+=dt;all+=dt;o.step&&o.step(i,t,dt);if(!end&&t>=L[i][0]){if(i<L.length-1){i++;en()}else fin()}},draw(dt){o.draw(Math.min(i,L.length-1),t,all)},press(k){if(k==='d'){SX.tap();fin()}}};
 actOn([{k:'d',n:'跳过',c:'#8a94a0'}],'');bars(1);scoreP(o.m,D_+1,o.fx);en()}
/* 钳老大登场 */
function crabIn(f){const B=BOSS.crab,[x,z]=W('vil',...B.at),y=hAt(x,z),g=[x+.5,z+7],gy=hAt(...g),pp=[x-4.6,z+1.5],an=(a,l,h,p=[x,z],py=y,th=1.4)=>camAt(p[0]+Math.sin(a)*l,py+h,p[1]+Math.cos(a)*l,p[0],py+th,p[1]);
 cineGo({m:'war',fx:[[.4,'rumble'],[5.4,'creak'],[6.6,'boo']],L:[
  [3.2,'钳老大：咔嚓咔嚓！这箱金橘子，是我捡到的！',k=>an(2.5+k*.35,PT?8.4:6.4,1.2+k*.5,undefined,undefined,1.8)],
  [2.4,'Gary：那是我的橘子！还给我！',k=>an(PI-.5+k*.15,PT?4.2:3.3,1.25,g,gy,1.05)],
  [2.9,'钳老大：有本事，就来拿！',k=>an(.35-k*.2,(PT?9.6:7.2)-k*1.6,1,undefined,undefined,1.7),()=>{SX.roar();shk=.9}],
  [3.2,'小橘：他冲起来停不住……咦，旁边有一根<b>木桩</b>！',k=>an(.9-k*.5,(PT?7.5:5.6)-k,2.1,pp,y,1.2),()=>SX.star()]],
  draw(i,t){const ba=i<1?PI+.2:i===1?PI*.6:0,up=i===2?Math.min(1,t*2.4):0,b=Math.sin(TT*3)*.05+(i===2?Math.abs(Math.sin(t*9))*.22*up:0),a=i===2?lerp(PI*.6,0,Math.min(1,t*2.6)):ba,s=Math.sin(a),c=Math.cos(a),q=1.32*(1+up*.12);prop('bcrab',x,y+b,z,q,a,-up*.12);for(const e of[-1,1]){const u=e*1.75,w=.5;prop('bclaw',x+c*u+s*w,y+1.15+b+up*.9,z-s*u+c*w,q,a-e*(.35-up*.3),-.12-up*(.7+Math.sin(t*22+e)*.18),0)}
   if(i===0&&Math.random()<.25)spark(x,y+3,z,1,[0xffd23a,0xfff0a0],2,{g:-1});if(i===2&&t<1.4&&Math.random()<.5)puff(x+(Math.random()-.5)*4,y+.2,z+(Math.random()-.5)*3,2,0xe8d0a0,3,3);
   manH('gary',i===1?1:0,g[0],gy,g[1],PI,1.75);if(S.own.includes('cat'))manH('cat',i===3?7:0,g[0]+1.3,gy,g[1]+.7,PI,1.25);prop('cpost',pp[0],hAt(...pp),pp[1],1.15,.3);if(i===3){prop('spir',pp[0]+.9,y+1.5+Math.abs(Math.sin(TT*6))*.35,pp[1]+1,1.3,.6);prop('excl',pp[0],y+3.1+Math.sin(TT*5)*.14,pp[1],1.5,TT*2)}}},f)}
/* 换存档：从头玩，或换回原来的 */
function swSave(){const o=LS.get('gsea1_b'),n=o?JSON.parse(o):{};save();window.NOSV=1;const c=JSON.stringify(S);if(!o){for(const k of['glx','glr','gld'])if(S[k]!==undefined)n[k]=S[k];LS.set('gsea1_b',c)}else{LS.set('gsea1_n',c);LS.set('gsea1_b','')}LS.set(SK,JSON.stringify(n));setTimeout(()=>location.reload(),150)}
IT.orgC=['圆橘子','',()=>{CG.push([new T.SphereGeometry(1,64,44),0xff8a14,mm(0,0,0,0,0,0,1,1,1)])}];
IT.orgB=['圆橘子','',()=>{CG.push([new T.SphereGeometry(1,64,44),0xff9420,mm(0,0,0,0,0,0,1,1,1)]);C(1,.05,.16,0x6a4428,0,1.05,0,10);for(const e of[-1,1])O_(.26,0x5cb848,e*.24,1.06,0,1.1,.16,.55,0,0,e*.3)}];
/* 封面摄影棚：app-tools/cover.js 用 */
function cover(o){if(o.m==='fruit')return coverF(o);const X=235,Z=60,mh=(k,f,x,y,z,a,h,rx=0,rz=0,c)=>{const d=figD(k,0,1);if(!d)return;const s=h/d.h;man(k,3,f,X+x,y,Z+z,a,s,s,c,rx,rz)},L=cA=>cA.setRGB(1.22,1.16,1.08);
 ACT={k:'cine',own:1,safe:1,pos:[X,Z],sky:{sky:o.m==='icon'?['#1f8cf0','#9fe4ff']:['#2a7cf0','#ffd9a0'],su:0xffe2b0,si:3.6,hi:2},step(){},press(){},cam(){const c=cam;if(o.m==='icon'){c.position.set(X+.1,2.1,Z+3.3);c.fov=33;c.updateProjectionMatrix();c.lookAt(X,1.98,Z)}else if(o.m==='girl'){c.position.set(X,2.3+(o.y||0),Z+(o.d||4.6));c.fov=36;c.updateProjectionMatrix();c.lookAt(X,2.1+(o.y||0),Z)}else if(o.m==='base'){c.position.set(X,2.3,Z+(o.d||5.1));c.fov=36;c.updateProjectionMatrix();c.lookAt(X,2.12,Z)}else{c.position.set(X+.2,2.5,Z+8.6);c.fov=46;c.updateProjectionMatrix();c.lookAt(X,2.65,Z)}},
  draw(){if(o.m==='icon'){prop('orgB',X,2.06,Z-1.7,1.32,.5);mh('gary',7,0,.62,0,.12,1.9,-.05,.06,L(cA));return}
   if(o.m==='base'){prop('orgC',X,-14,Z-.6,15,.4);const f=o.f||0;mh('gary',f,-1.55,.98,.2,.1,2.3,0,0,L(cA));{const d=figD('gary',1,2);if(d){const q=2.3/d.h;at3(inst('fSK'+f,d.F[f],CHS,2),X,.98,Z+.35,q,q,q,0,0,0,L(cA))}}mh('momo',f,1.55,.98,.2,-.1,2.3,0,0,L(cA));return}
   const R=6,oy=(x,z)=>-5+Math.sqrt(R*R-x*x-(z+.6)*(z+.6));prop('orgC',X,-5,Z-.6,R,.4);prop('bocto',X-6.4,-1.2,Z-13,1.55,.4);for(const[x,z,s,r]of[[-4.7,-1.6,.85,.3],[4.9,-1.8,.9,-.32],[7.4,-6,1.25,-.25],[-8,-5,1.2,.3]])prop('bten',X+x,-1.6,Z+z,s,x,0,r);
   prop('pship',X+5.4,.1,Z-11,1.45,-.45,0,.1);mh('dave',7,5.4,2.2,-10.5,-.3,2.3);prop('panH',X+5.4,4.4,Z-10.5,1.4,-.3,0,0,cA.setHex(0xffd860));
   const at_=(k,f,x,z,a,h,up=0,rz=-x*.09)=>mh(k,f,x,oy(x,z)-.04+up,z,a,h,0,rz,L(cA));at_('granny',0,-2.35,-.5,.3,1.75);at_('knight',1,2.35,-.5,-.3,1.8);at_('pumpkin',7,-1.25,-1.7,.12,1.85,.55);at_('astro',7,1.2,-1.7,-.12,1.85,.6);at_('cat',7,-1.35,1.35,.3,1.4,.12);at_('penguin',0,1.35,1.35,-.3,1.35);at_('gary',7,0,.9,0,2.3,0,.03);prop('spnG',X-.78,oy(0,.9)+1.02,Z+1,1.18,.3,.02,.3);prop('spir',X+2.6,4.35,Z-.4,1.25,-.4,0,-.15);
   let q=3;const r=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<13;i++){const a=r()*6.28,d=3+r()*3;prop('orange',X+Math.cos(a)*d,1.2+Math.abs(Math.sin(a))*d*.95,Z-2-r()*3,.8+r()*.9,r()*6,r()*6)}}};st='play';bars(0)}

/* 消消乐的封面：果园里，老奶奶和 Gary 抱着一大篮水果 */
function coverF(o){const[X,Z]=V7(-28,17.5),y0=hAt(X,Z),L=cA=>cA.setRGB(1.24,1.18,1.1),mh=(k,f,x,z,a,h)=>{const d=figD(k,0,1);if(!d)return;const s=h/d.h;man(k,3,f,X+x,hAt(X+x,Z+z),Z+z,a,s,s,L(cA),0,0)};
 ACT={k:'cine',own:1,safe:1,pos:[X,Z],sky:{sky:['#4ab4f4','#fff0c8'],su:0xfff0c8,si:3.4,hi:2.1},step(){},press(){},cam(){const c=cam;c.position.set(X+.1,y0+2.05,Z+(o.d||6.4));c.fov=o.v||44;c.updateProjectionMatrix();c.lookAt(X,y0+(o.y||1.55),Z)},draw(){mh('granny',7,-1.35,.2,.22,1.95);mh('gary',7,1.3,.1,-.22,2.15);mh('cat',7,2.5,.9,-.5,1.3);mh('penguin',0,-2.6,.8,.5,1.25);
  for(const[x,z,s]of[[-3.1,-1,1],[3.3,-.8,1.1]])prop('crate',X+x,hAt(X+x,Z+z),Z+z,s,.3)}};st='play';bars(0)}
