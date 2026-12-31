/* ---------- 僵尸开火车 ----------
   一列僵尸一个跟一个走，领头的头上顶着一颗橘子。你往哪跑，整列就往哪弯。
   绕个大弯再回头，一颗橘子就能从头穿到尾：这一排是你自己排出来的。 */
let TR={},trI=0,trN=0,trT=0,trQ=0,CW='',KW={},MPn=0,MPk='',LH='',DRL=0,prT=-9;
const trAt=()=>MDE?20+trN*32:[.2,.47,.8][trN]*dur;
function trReset(){TR={};trN=0;trT=0;trQ=0;KW={};MPn=0;MPk='';LH='';DRL=0;prT=-9}
/* 从画面边上开进来：找一个最空、最直的方向 */
function trGo(cars,len){let ba=0,bs=-1;const wide=W>H,R0=wide?Math.min(15,8*W/H+1):9.5;for(let i=0;i<18;i++){const a=Math.random()*6.283,ex=Math.sin(a),ez=Math.cos(a),r=Math.min(R0/Math.max(.01,Math.abs(ex)),12/Math.max(.01,Math.abs(ez)),16);let s=0;for(let k=0;k<len;k++){const x=HX+ex*(r+k*.95),z=HZ+ez*(r+k*.95);if(Math.abs(x)<AR-1&&Math.abs(z)<AR-1)s++}if(s>bs){bs=s;ba=a}}
 const ex=Math.sin(ba),ez=Math.cos(ba),r=Math.min(R0/Math.max(.01,Math.abs(ex)),12/Math.max(.01,Math.abs(ez)),16);for(let c=0;c<cars;c++){const id=++trI,o=cars>1?(c?1.5:-1.5):0;let fo=null,n=0;for(let k=0;k<len;k++){const x=cl(HX+ex*(r+k*.95)-ez*o,-AR+1,AR-1),z=cl(HZ+ez*(r+k*.95)+ex*o,-AR+1,AR-1),q=spawn(k%4===3&&night>4?'run':'walk',x,z,{tr:id,fo,rise:.35+k*.03});q.v=k?2.35:1.5+Math.min(.35,night*.03);q.hp=q.mx=q.hp*.72;fo=q;n++}TR[id]={n,all:n,t:t}}
 if(!bot){big('🚂 僵尸开火车！',S.trs?'绕个弯，回头打一串':'绕个大弯再回头，一颗橘子穿一串');SFX.honk();setTimeout(()=>SFX.honk(),950);if(!S.trs){S.trs=1;save()}}}
function trTick(dt){if(boss||over||tut||SG.o)return;if(trQ>0&&(trQ-=dt)<=0){trGo(2,Math.min(9,6+(night>>1)));return}if((trN<3||MDE)&&t>=trAt()){const k=trN++;trGo(k%3?2:1,Math.min(10,6+(k%3)+Math.min(2,night>>2)))}}
/* 跟着前面那一只走；前面的倒了，就自己当领头 */
function trWay(q,dx,dz){const f=q.fo;if(!f||f.dead){q.fo=null;if(q.v>1.9)q.v=1.5+Math.min(.35,night*.03);return null}const x=f.x-q.x,z=f.z-q.z,l=Math.hypot(x,z)||.01;return l<.78?[0,0,1]:[x,z,l]}
function trDie(q){const T_=TR[q.tr];if(!T_||--T_.n>0)return;delete TR[q.tr];const s=t-T_.t;DRL++;coins+=6;items.push({k:rnd(['burger','magnet','drink','bomb']),x:q.x,z:q.z,t:0});if(!bot){big('🚂💥 整列脱轨！','橘子 +6，还掉了一件道具');SFX.evo();shake=Math.max(shake,.4);ring(q.x,q.z,4,0xffb02e,.4)}}
/* 一颗穿过好几只：越穿越痛，越穿越响 */
function prc(s,n,q){if(n>MPn){MPn=n;MPk=s.k}if(bot)return;once('pr'+n,45,()=>{beep(392*2**(Math.min(n,10)*2/12),.09,'triangle',.075);beep(784*2**(Math.min(n,10)*2/12),.06,'sine',.03)});if(n>=3)num(q.x,q.z,'串 '+n+'！',n>4?'#ff7a3a':'#ffb84a');if(n>=4){ring(q.x,q.z,.9+n*.12,0xffb02e,.2);if(t-prT>2.2){prT=t;const g=n>6?3:n>4?2:1;coins+=g;toast((WP[s.k]?WP[s.k].i:'')+' 一穿 '+n+'！橘子 +'+g,1200)}}}
/* 进化还差什么：只说这局真的还拿得到的 */
function evoH(o){if(o.t==='w'){const w=WP[o.k],p=w.p,has=pl[p],full=Object.keys(pl).length>=6;if(!isO(p))return'';if(has)return o.l>=5?`<em class="ok">${w.i} 5 级 ＋ ${PA[p].i}${PA[p].n} ✓　条件齐了，等「${w.e}」出现</em>`:`<em>${w.i} ${o.l}／5　${PA[p].i}${PA[p].n} ✓　再升 ${5-o.l} 级就能进化</em>`;if(full)return o.l>=3?'<em class="no">道具格满了，这局进化不了，下局可以试</em>':'';return o.l>=2?`<em>${w.i} ${o.l}／5　还差 ${PA[p].i}${PA[p].n}</em>`:''}
 if(o.t==='p'){const L=Object.keys(wl).filter(k=>WP[k].p===o.k&&wl[k]<6);return L.length?`<em class="${L.some(k=>wl[k]>=5)?'ok':''}">${L.map(k=>`${WP[k].i} ${wl[k]}／5`).join('　')}　${L.some(k=>wl[k]>=5)?'装上就能等进化':'5 级时能进化'}</em>`:''}return''}
/* 每样武器最爽的走法，第一次升到 3 级时说一句 */
const WAY={orange:'带成一排再回头打，一颗穿一串',pan:'沿着人群外面扫，打一片就换边',yarn:'绕小圈跑，让它们自己撞上来',ice:'等它们围过来再放',bomb:'把它们引成一堆再炸',chili:'跑圈圈，让后面的踩火',slip:'站在中间，去回都打得到',fish:'带成一排，一根穿一串',goose:'你跑你的，大鹅自己追',bolt:'让它们挤在一起，电会跳'};
function wayS(o){if(o.t!=='w'||o.l!==3||!WAY[o.k])return;S.wy=S.wy||{};if(S.wy[o.k])return;S.wy[o.k]=1;save();setTimeout(()=>toast(WP[o.k].i+' '+WAY[o.k],3000),350)}
/* 战报：只挑最值得说的一句 */
function zLine(win){const o=[],b=Object.keys(KW).filter(k=>WP[k]).sort((a,c)=>KW[c]-KW[a])[0];if(MPn>=4)o.push(`<div><span>${WP[MPk]?WP[MPk].i:'🍊'} 最长一串</span><small>一颗穿过 ${MPn} 只</small></div>`);else if(DRL)o.push(`<div><span>🚂 僵尸火车</span><small>打翻 ${DRL} 列</small></div>`);else if(b)o.push(`<div><span>最能打的 ${WP[b].i} ${wl[b]===6?WP[b].e:WP[b].n}</span><small>${KW[b]} 只</small></div>`);if(!win&&LH)o.push(`<div><span>最后扑倒你的</span><small>${LH}</small></div>`);return o.join('')}
