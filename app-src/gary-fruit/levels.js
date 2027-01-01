/* ---------- 关卡：36 种盘面、15 个地方，每 10 关一个主题。同一关每次都一样；几步是用机器人玩几百次量出来的 ---------- */
import {rng,maskOf} from './rules.js';
import {MV,EZ,S3,S2} from './steps.js';
/* 盘面：名字、样子、可以怎么掉（s4=转四分之一圈还是一样） */
export const SH={
 round:['圆圆的橘子','..###../.#####./#######/#######/#######/.#####./..###..','s4'],heart:['爱心','.##.##./#######/#######/#######/#######/.#####./..###..'],plus:['大十字','..###../..###../#######/#######/#######/..###../..###..','s4'],
 ring:['甜甜圈','#######/#######/##...##/##...##/##...##/#######/#######','s4 loop'],stairs:['楼梯','###...../####..../######../########/########/..######/....####/.....###'],gem:['宝石','...##.../..####../.######./########/########/.######./..####../...##...','s4'],
 cloud2:['上下两朵云','#######/.#####./#######/#######/......./#######/#######/.#####./#######','pt'],twins:['左右两块','###.###/###.###/###.###/###.###/###.###/###.###/###.###/###.###','x'],glass:['沙漏','#######/#######/.#####./..###../..###../.#####./#######/#######'],
 tall:['长长的','#####/#####/#####/#####/#####/#####/#####/#####/#####','belt'],wide:['扁扁的','########/########/########/########/########','belt side'],hbar:['大写 H','###.###/###.###/###.###/#######/#######/###.###/###.###/###.###'],
 xmark:['大叉叉','##....##/###..###/.######./..####../..####../.######./###..###/##....##','s4'],rooms:['四个房间','###.###/###.###/#######/.#####./#######/###.###/###.###'],cheese:['有洞的芝士','#######/#.###.#/#######/###.###/#######/#.###.#/#######/#######'],
 tee:['大写 T','#######/#######/#######/..###../..###../..###../..###../..###..'],cup:['杯子','###.###/###.###/###.###/###.###/#######/#######/#######/.#####.'],house:['小房子','...#.../..###../.#####./#######/#######/#######/###.###/###.###'],
 bfly:['蝴蝶','##....##/###..###/########/########/########/###..###/##....##'],cat:['猫脸','#......#/##....##/########/########/########/########/.######./..####..'],fish:['小鱼','..####.#/.#######/########/########/.#######/..####.#','side'],
 crown:['皇冠','#..##..#/##.##.##/########/########/########/########/.######.'],snake:['小蛇','#####../#####../######./.#####./.######/..#####/..#####'],tree:['圣诞树','...#.../..###../.#####./..###../.#####./#######/#######/..###../..###..'],
 bottle:['瓶子','..##../..##../.####./######/######/######/######/######/.####.'],smile:['笑脸','.######./########/##.##.##/########/########/##....##/###..###/.######.'],gee:['大写 G','.######./########/###...../###.####/###.####/###...##/########/.######.'],
 lanes:['三条巷子','##.##.##/##.##.##/##.##.##/##.##.##/##.##.##/##.##.##/##.##.##/##.##.##','belt'],pyra:['金字塔','...##.../..####../..####../.######./.######./########/########'],funnel:['漏斗','########/########/.######./.######./..####../..####../..####..'],
 frame:['相框','########/########/########/###..###/###..###/########/########/########','s4'],boat:['小船','...##.../..####../.######./...##.../########/########/.######./..####..'],moon:['月亮','..#####./.######/#####../####.../####.../#####../.######/..#####.'.replace('..#####./.######','.#####./######.').replace('.######/..#####.','######./.#####.')],
 key:['钥匙','.######./########/###..###/###..###/########/.######./..###.../..#####./..###...'],square:['方方的','#######/#######/#######/#######/#######/#######/#######','s4 side belt'],bridge:['大桥','########/########/########/##.##.##/##.##.##/##.##.##/##.##.##','belt']};
const KEYS=Object.keys(SH),has=(k,f)=>(SH[k][2]||'').includes(f);
/* 15 个地方：名字、前十关和后十关的主题、东西、小故事 */
export const PL=[
 {k:'orch',n:'老奶奶的果园',t:['大家来排队','装满的箱子'],a:[],b:['box'],s:['老奶奶要拍全家福，可是每个人都站在果园里不肯走。','把三个一样的凑在一起，他就会哭着跑回家！'],e:'大鹅霸占了果园，说这里是他的。把他赶走！'},
 {k:'kit',n:'Gary 的厨房',t:['番茄酱会爬','冰箱坏了'],a:['ket'],b:['ice'],s:['Gary 说要煮大餐，结果番茄酱自己爬出来了。','不擦掉，它每一步都会再长一格。'],e:'番茄酱瓶站起来了，它很生气，因为没有人盖盖子。'},
 {k:'sea',n:'橘子海滩',t:['橘子要回家','吹泡泡'],a:['org'],b:['bub'],s:['橘子坐在小桶里，想回到海边的船上。','把它下面的人收走，它就会掉下去。'],e:'大螃蟹堵在沙滩上，两只钳子剪来剪去。'},
 {k:'yarn',n:'毛线屋',t:['谁弄乱了毛线','嘘，午睡时间'],a:['yarn'],b:['slp'],s:['小猫进了老奶奶的毛线屋。后来的事，大家都看到了。','在毛线旁边收人，毛线就会松开。'],e:'毛线自己长出了眼睛。老奶奶说：这不是我织的。'},
 {k:'snow',n:'雪山',t:['厚厚的冰','冰里的箱子'],a:['ice2'],b:['ice','box2'],s:['企鹅说要带大家回老家看看，然后所有人都冻住了。','厚的冰要敲两次。'],e:'雪人不让大家下山，他说一个人很无聊。'},
 {k:'farm',n:'小鸡农场',t:['蛋里有人','绳子绑住了'],a:['egg'],b:['egg','rope'],s:['小鸡躲在蛋里，不敢出来。','在蛋的旁边收人，敲两下它就出来了。'],e:'公鸡说早上五点才可以进来，现在是下午三点。'},
 {k:'rail',n:'火车站',t:['行李会走路','搬不完的箱子'],a:['belt','org'],b:['belt','box2'],s:['行李带停不下来，站在上面的人一直往前走。','每走一步，他们就往前一格。先看好再动手。'],e:'火车头说：没有买票的，一个都不准过。'},
 {k:'night',n:'夜市',t:['穿过传送门','酱料打翻了'],a:['x','ket'],b:['ket','yarn'],s:['夜市有两边，中间隔着一条河。Dave 挖了一个传送门。','从左边掉下去，会从右边上面出来。'],e:'章鱼有八只手，每一只都拿着你的橘子。'},
 {k:'fair',n:'游乐场',t:['会转的盘子','转啊转'],a:['rot'],b:['rot','box','bub'],s:['整个盘子会转！Gary 已经有点想吐了。','每走三步，盘子就转四分之一圈。'],e:'大气球飞走以前，还想再闹一次。'},
 {k:'wash',n:'洗衣店',t:['泡泡和绳子','湿湿滑滑'],a:['rope','bub'],b:['rope','ice'],s:['大家的衣服都挂在绳子上，人也在。','把绑住的人连起来，绳子就断了。'],e:'洗衣机吃了三只袜子，现在还想吃人。'},
 {k:'wood',n:'会变的森林',t:['森林会变形','走一走就不见'],a:['morph'],b:['morph','slp'],s:['这座森林走几步就换一个样子。','地方会不见，也会多出来。别怕，慢慢看。'],e:'大蘑菇说：吃了我，你也会变形。没有人想吃。'},
 {k:'sand',n:'大沙漠',t:['口渴的橘子','铁箱子'],a:['org','ice'],b:['org','box3'],s:['橘子走了三天三夜，桶里一滴水都没有。','把它们送到最底下，那里有水井。'],e:'仙人掌张开双手，想要一个拥抱。千万不要。'},
 {k:'cake',n:'糖果镇',t:['黏黏的糖丝','蛋糕里有小鸡'],a:['yarn','belt'],b:['egg','ket'],s:['糖果镇的路是黏的，走一步黏一步。','糖丝和毛线一样，在旁边收人就会断。'],e:'蛋糕自己走下桌子了，因为没有人唱生日歌。'},
 {k:'star',n:'太空站',t:['往上掉','两边都掉'],a:['up','box2'],b:['split','bub'],s:['这里没有地上，人会往上掉！','从下面补进来。想收上面的，要反过来想。'],e:'外星人听说 Gary 有很多橘子，特地开飞碟来看。'},
 {k:'king',n:'橘子城堡',t:['Dave 的捣蛋','全部一起来'],a:['mis','box2'],b:['mis','ice','rope'],s:['Dave 给自己做了一顶王冠，说整座城堡的橘子都是他的。','他会伸手把人换来换去。有时候还会帮倒忙。'],e:'最后一关！Dave 国王坐在正中间。把橘子要回来！'}];
const BA=[['mix'],['ket'],['box'],['yarn'],['slp'],['box','mix'],['box','box'],['ket','mix'],['mix','bub'],['bub','rope'],['slp','mix'],['yarn','box'],['ket','yarn'],['mix','box'],['mix','ket','slp','box']];
export const place=n=>((n-1)/20|0)%PL.length,round=n=>(n-1)/(20*PL.length)|0;
const TW=['photo','guard','duel'];
/* 每一关是哪一种：平常、反转、大关、大王 */
export const kind=n=>{const k=(n-1)%20;return k===19?'boss':k===7||k===14?TW[(((n-1)/20|0)*2+(k>10?1:0))%3]:k===9?'big':''};
/* 摆东西的花样：分数小的先摆，左右对称 */
const PT=[(x,y,w,h)=>Math.hypot(x-w,y-h),(x,y,w,h)=>-y+Math.abs(x-w)*.01,(x,y,w,h)=>-Math.max(Math.abs(x-w)/(w||1),Math.abs(y-h)/(h||1)),(x,y,w,h)=>((x+y)&1)*50-y,(x,y,w,h)=>(Math.round(Math.abs(x-w))&1)*50-y,(x,y,w,h)=>(y&1)*50-y,(x,y,w,h)=>-Math.abs(x-w)*3-y*.1,(x,y,w,h)=>Math.abs(Math.abs(x-w)-Math.abs(y-h)),(x,y,w,h)=>Math.abs(Math.hypot(x-w,y-h)-2.2)];
/* 松紧：0 最多 … 6 最少；7、8 比 0 还要多，给几步就会过完的关用。量的时候自动选，太难就松一格 */
export const FZ=[1.45,1.2,1,.84,.7,.56,.44,1.9,2.5];const GD=[[2,2,24],[2,1,22],[3,2,22],[3,1,20],[3,1,16],[4,1,18],[5,1,16]],DK=[[.62,0],[.5,0],[.42,5],[.34,4],[.26,3],[.2,3],[.1,2]];
/* 每一关的形状：要跟前三关不一样，所以从第 11 关一路排上来记着。先开哪一关，排出来都一样 */
const FIRST=['round','heart','cat','plus','stairs','house','ring','gem','bfly','crown'],SQ=[''];
function shape(n,R){const P=PL[place(n)],k=(n-1)%20,kd=kind(n),mech=k<10?P.a:P.b,pi=place(n),tw=TW.includes(kd)?kd:'';for(let q=SQ.length;q<n;q++){const r=rng(q*7919+41);for(let i=0;i<5;i++)r();SQ[q]=shape(q,k=>r()*k|0)}
 const ks0=KEYS.filter(s=>mech.includes('rot')&&!tw?has(s,'s4'):mech.includes('belt')&&!tw?has(s,'belt')||has(s,'loop')&&!mech.includes('org'):mech.includes('x')?has(s,'x')||has(s,'pt'):mech.includes('up')||mech.includes('split')?!has(s,'x')&&!has(s,'pt'):!has(s,'x'));
 let sh=n<=10?FIRST[n-1]:ks0[(R(97)*13+n*5)%ks0.length];if(n>10){const p=ks0.indexOf(sh);for(let q=0;q<4&&[1,2,3].some(e=>n-e>10&&SQ[n-e]===sh);q++)sh=ks0[(p+q+1)%ks0.length]}if(tw==='photo')sh=['square','round','house','gem','heart','wide'][R(6)];if(tw==='guard')sh=['square','cup','bottle','house','funnel'][R(5)];if(tw==='duel')sh=['gem','round','wide','xmark','bfly','smile'][R(6)];if(kd==='boss')sh=['square','round','funnel','cat','square','heart','pyra'][pi%7];return SQ[n]=sh}
export function level(n,o={}){const ez0=o.ez??(n<=EZ.length?EZ[n-1]:2),fz=FZ[ez0],ez=ez0>6?0:ez0;const r=rng(n*7919+41),R=k=>r()*k|0,pi=place(n),rd=round(n),P=PL[pi],k=(n-1)%20,dec=k<10?0:1,kd=kind(n),D=Math.min(1,(n-1)/220),mech=(dec?P.b:P.a).slice();
 /* 几种头：新手四种；六种的比较难 */let T=n<=6?4:n<=24?5:kd==='big'||n>60&&n%7===3&&ez<4?6:5;if(mech.includes('ket')&&T>5)T=5;if(ez>4&&n>6)T=Math.min(T,n<40?4:5);let c=[0,1,2,3,4,5];for(let i=5;i>0;i--){const j=R(i+1);[c[i],c[j]]=[c[j],c[i]]}if(n===1)c=[0,3,4,5,1,2];
 const tw=TW.includes(kd)?kd:'';
 /* 盘面 */const sh=shape(n,R);
 const{W,H,m}=maskOf(SH[sh][1]),N=W*H,L={n,sh,W,H,m,c:c.slice(0,T),g:[],mv:0,ice:{},ob:{},rope:{},slp:{},bub:[],fl:'d',tw,kd,mech,pi};
 if(has(sh,'x'))L.fl='x';if(!tw&&kd!=='boss'){if(mech.includes('up'))L.fl='u';if(mech.includes('split'))L.fl='s';if(rd&&n%9===4&&has(sh,'side'))L.fl=R(2)?'r':'l'}if(tw&&pi===13)L.fl='d';
 const cells=[];for(let i=0;i<N;i++)if(m[i])cells.push(i);const w=(W-1)/2,h=(H-1)/2,used=new Set(),last=new Set();for(let x=0;x<W;x++)for(let y=H-1;y>=0;y--)if(m[y*W+x]){last.add(y*W+x);break}
 const pick=(q,no,pt)=>{const f=PT[pt??R(PT.length)],l=cells.filter(i=>!used.has(i)&&!(no&&no.has(i))).map(i=>[f(i%W,i/W|0,w,h)+Math.abs(i%W-w)*.013+r()*.004,i]).sort((a,b)=>a[0]-b[0]).slice(0,q).map(l=>l[1]);return l};
 const q=(a,b)=>Math.round(a+(b-a)*D),goal=(k,n)=>n&&L.g.push({k,n}),AR=cells.length/48;
 if(kd==='boss'){let bx=Math.floor(w),by=Math.floor(h);const i=by*W+bx;for(const j of[i,i+1,i+W,i+W+1])used.add(j);L.boss={i,hp:Math.round((30+n*.06+pi*1.2)*fz),act:BA[pi],ev:pi<2?4:3,v:pi<3?1:2};goal('boss',L.boss.hp);if(pi>1){const e=['ice','box','ice','bub','box'][pi%5];if(e==='ice'){for(const j of pick(8,null,2))L.ice[j]=1}else if(e==='box'){for(const j of pick(4,last,6)){L.ob[j]={k:'box',h:1};used.add(j)}}}return fin()}
 if(tw==='photo'){/* 相框：2×2 到 2×3 */const fw=n<60?2:R(2)?3:2,fh=fw===3||n<100?2:3,x0=Math.round((W-fw)/2),y0=Math.round((H-fh)/2);L.photo={};L.fr={x:x0,y:y0,w:fw,h:fh};let z=0;const o=L.c.slice(0,5);for(let v=0;v<fh;v++)for(let u=0;u<fw;u++)L.photo[(y0+v)*W+x0+u]=o[z++%o.length];L.c=o;goal('photo',fw*fh);L.mech=[];return fin()}
 if(tw==='guard'){L.guard={ev:GD[ez][0],hp:GD[ez][1]};L.g=[{k:'sur',n:3}];L.mech=[];L.gmv=GD[ez][2];return fin()}
 if(tw==='duel'){L.duel={n:n<100?50:n<200?60:70,sk:DK[ez][0],nap:DK[ez][1]};L.g=[{k:'duel',n:L.duel.n}];L.mech=[];L.gmv=99;return fin()}
 /* ---- 平常的关 ---- */const main=mech.filter(e=>!['x','up','split','rot','belt','morph','mis'].includes(e)),lite=k%10===0,heads=n<=10||[1,4].includes(k%10)||!main.length;let use=heads&&n>10&&k%10!==4?[]:main.slice(0,k%10<3?1:3);if(n>40&&[6,9].includes(k%10)){const p0=PL[(pi+14-R(3))%PL.length],e=[...p0.a,...p0.b].filter(e=>['box','ice','ket','yarn','slp','egg','rope','bub'].includes(e));if(e.length){const z=e[R(e.length)];if(!use.some(u=>u.slice(0,3)===z.slice(0,3)))use.push(z)}}
 const f=(lite?.55:kd==='big'?1.15:1)*fz;let nz=0;
 for(const e of use){const b=e.replace(/\d/,''),lv=+(e.match(/\d/)||[1])[0];
  if(b==='ice'){const l=pick(Math.round(q(15,30)*f*AR));l.forEach((i,z)=>L.ice[i]=lv>1||D>.35&&z%3===0?2:1);goal('ice',l.length)}
  if(b==='box'){const l=pick(Math.round(q(9,17)*f*AR),last);l.forEach((i,z)=>{L.ob[i]={k:'box',h:lv>2?(z%2?3:2):lv>1?(z%3?2:1):D>.4&&z%4===0?2:1};used.add(i)});goal('box',l.length)}
  if(b==='yarn'){const l=pick(Math.round(q(8,15)*f*AR),last);l.forEach((i,z)=>{L.ob[i]={k:'yarn',h:D>.3&&z%2?2:1};used.add(i)});goal('yarn',l.length)}
  if(b==='egg'){const l=pick(Math.round(q(5,9)*f*AR),last,[3,6,8,4][R(4)]);l.forEach(i=>{L.ob[i]={k:'egg',h:2};used.add(i)});goal('egg',l.length)}
  if(b==='ket'){const l=pick(Math.round(q(6,10)*f*AR)+1,null,[1,6,2][R(3)]);l.forEach(i=>{L.ob[i]={k:'ket',h:1};used.add(i)});L.ks=D<.35||ez>2?2:1;goal('ket',l.length)}
  if(b==='rope'){const l=pick(Math.round(q(9,17)*f*AR),null,[2,3,5,8][R(4)]);l.forEach(i=>{L.rope[i]=1;used.add(i)});goal('rope',l.length)}
  if(b==='slp'){const l=pick(Math.round(q(8,14)*f*AR),null,[0,3,4,8][R(4)]);l.forEach(i=>{L.slp[i]=2;used.add(i)});goal('slp',l.length)}
  if(b==='bub'){const l=pick(Math.round(q(8,14)*f*AR),null,1);l.forEach(i=>{L.bub.push(i);used.add(i)});goal('bub',l.length)}
  if(b==='org'){const t=Math.round(q(2,4)*(lite?.6:1)*Math.min(1,fz+.1))||1;L.org={n:Math.max(1,t),cap:n<60?1:2};goal('org',L.org.n)}nz++}
 {/* 占住格子的东西不超过四成，人要有地方站 */const O=Object.keys(L.ob).length+Object.keys(L.rope).length+Object.keys(L.slp).length,mx=cells.length*.42;if(O>mx){let x=Math.ceil(O-mx);for(const g of L.g.slice().reverse()){const c={rope:L.rope,slp:L.slp}[g.k];const ks=c?Object.keys(c):Object.keys(L.ob).filter(i=>L.ob[i].k===g.k);while(x>0&&ks.length>4){const i=ks.pop();delete(c||L.ob)[i];g.n--;x--}}}}L.g=L.g.slice(0,3);
 if(ez0===8&&L.g.length<4)goal('h'+L.c[0],18);
 const hn=heads?(n<=2?1:n<8?2:nz?1:n<40?2:3):L.g.length>1?0:k%3===0?0:1;for(let i=ez0===8?1:0;i<hn&&L.g.length<4;i++)goal('h'+L.c[i],n===1?12:n===2?20:n<8?Math.round((22+n+R(4))*fz):Math.round(((hn===1?40:hn===2?32:26)*(nz?.62:1)+D*14+R(7))*fz));if(!L.g.length)goal('h'+L.c[0],36);
 if(mech.includes('rot')&&has(sh,'s4'))L.rot=k<10?3:2+R(2);if(mech.includes('mis'))L.mis=k<10?2:2;
 if(mech.includes('belt')){L.belt=belts(sh,W,H,m,used,L);if(!L.belt.length)delete L.belt}
 if(mech.includes('morph')){/* 变形：把外圈或中间的一些格子收起来 */const m2=m.slice(),pt=PT[[2,0,4,6][R(4)]],l=cells.filter(i=>!used.has(i)&&!L.ice[i]).map(i=>[pt(i%W,i/W|0,w,h)+Math.abs(i%W-w)*.01,i]).sort((a,b)=>a[0]-b[0]).slice(0,Math.round(cells.length*.22)).map(l=>l[1]);for(const i of l)m2[i]=0;for(let i=0;i<N;i++)if(!m[i]&&i%W>0&&i%W<W-1&&m2[i-1]&&m2[i+1])m2[i]=1;L.morph={ev:3,m:m2}}
 return fin();
 function fin(){L.ez=ez0;L.mv=o.mv||L.gmv||(n<=MV.length?MV[n-1]:0)||guess(L);L.s3=o.s3??(n<=S3.length?S3[n-1]:Math.round(L.mv*(L.guard?10:.5)));L.s2=o.s2??(n<=S2.length?S2[n-1]:Math.round(L.mv*.2));return L}}
/* 三颗、两颗星的门槛。平常和全家福：要剩几步，开局送了特别的人（b 个）比较好过，所以要再多剩一点；保护小鸡：收掉几个头；抢人：Dave 不能收到几个 */
export const need3=(L,b=0)=>{if(L.tw==='guard')return[L.s3,0];if(L.tw==='duel')return[Math.ceil(L.duel.n*.34),Math.ceil(L.duel.n*.56)];const u=s=>L.mv-Math.max(1,Math.round((L.mv-s)*(1-.105*b))),a=u(L.s3);return[a,Math.max(1,Math.min(a-1,u(L.s2)))]};
/* 输送带：绕圈，或是整排来回 */
function belts(sh,W,H,m,used,L){const o=[],ok=i=>m[i]&&!used.has(i);if(has(sh,'loop')){const p=[];for(let x=1;x<W-2;x++)p.push(W+x);for(let y=1;y<H-2;y++)p.push(y*W+W-2);for(let x=W-2;x>1;x--)p.push((H-2)*W+x);for(let y=H-2;y>1;y--)p.push(y*W+1);if(p.every(ok))o.push(p);return o}
 const R=sh==='lanes'||sh==='bridge'?[H-1]:sh==='tall'?[2,H-3]:[1,H-2];for(const y of R){const p=[];for(let x=0;x<W;x++)if(m[y*W+x])p.push(y*W+x);if(p.length>3){for(const i of p){delete L.ob[i];delete L.ice[i];delete L.rope[i];delete L.slp[i]}o.push(y%2?p:p.reverse())}}
 for(const g of L.g)if(['box','yarn','egg','ket','ice','rope','slp'].includes(g.k)){const c={ice:L.ice,rope:L.rope,slp:L.slp}[g.k];g.n=c?Object.keys(c).length:Object.values(L.ob).filter(o=>o.k===g.k).length}L.g=L.g.filter(g=>g.n>0);if(!L.g.length)L.g.push({k:'h'+L.c[0],n:34});return o}
/* 300 关以后还没量过的：先估，再由手机自己试玩几十次修正 */
export function guess(L){let s=8;for(const g of L.g)s+=g.k[0]==='h'?g.n*.55:g.k==='boss'?g.n*.8:g.k==='org'?g.n*7:g.n*1.3;return Math.max(18,Math.min(60,Math.round(s)))}
