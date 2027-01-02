/* ---------- 动作 ----------
   Gary 平常是一张没盼头的臭脸：眼皮半垂、眉毛压着、胡子下垂，开心也一样。身体越夸张，脸越没表情。
   每个函数给出「这一刻想摆成什么姿势」，由 blend 慢慢靠过去，所以动作之间不会跳。 */
import {PI,H2,cl,mix,sm,E,kf,ap,rnd,sg} from './kit.js';
import {BASE,KEYS} from './gary.js';
const SKIP=new Set(['x','y','z','mR','mL','tR','tP','bz2']),FEET=new Set(['fx','fy','fz','fp','gx','gy','gz','gp','hip']),FACE=new Set(['bh','ba','bs','lid','eye','px','py','ps','mo','mw','ms','tooth','mu','puff']);
/* k: 身体多快跟上；脚要更快，才不会滑步 */
export function blend(P,o,dt,k=16){for(const n of KEYS){if(SKIP.has(n))continue;const v=o[n]??BASE[n];P[n]=ap(P[n],v,n==='yaw'?(o.ky||Math.min(k,11)):FEET.has(n)?(o.kf||Math.max(k,38)):FACE.has(n)?Math.max(k,20):k,dt)}}
export const snap=(P,o)=>{for(const n in o)if(n in P)P[n]=o[n]};
/* 一只脚走一圈：踩住的时候，脚往后的速度刚好等于人往前的速度 */
export function foot(u,L,duty,lift,hs=.35,to=.75){u-=Math.floor(u);if(u<duty){const t=u/duty;return[0,mix(L/2,-L/2,t),t<.18?hs*(1-t/.18):t>.72?-to*.55*((t-.72)/.28):0]}const t=(u-duty)/(1-duty),e=sm(t);return[lift*Math.sin(PI*Math.pow(t,.8)),mix(-L/2,L/2,e),mix(-to,hs,sm(t*1.1))]}
/* 步子长度跟速度走，返回每秒几圈 */
export const gait={stroll:{L:.40,d:.62,lift:.07},sneak:{L:.46,d:.6,lift:.24},run:{L:.66,d:.42,lift:.2},carry:{L:.34,d:.6,lift:.1},chase:{L:.72,d:.42,lift:.24},panic:{L:.56,d:.4,lift:.3}};
export const rate=(m,v)=>{const g=gait[m],L=g.L*mix(.72,1.12,cl(v/3));return v*g.d/L};
export function loco(m,ph,v,dir,o={}){const g=gait[m],L=g.L*mix(.72,1.12,cl(v/3)),mv=cl(v/.25),a=foot(ph,L*mv,g.d,g.lift*mv),b=foot(ph+.5,L*mv,g.d,g.lift*mv),s=Math.sin(ph*PI*2),c2=Math.cos(ph*PI*4),q={...BASE};q.fy=a[0];q.fz=a[1]+.02;q.fp=a[2]*mv;q.gy=b[0];q.gz=b[1]+.02;q.gp=b[2]*mv;q.fx=q.gx=.115;q.ft=.18;q.side=-s*.022*mv;q.yaw=dir*.96;
 if(m==='stroll'){/* 背着手散步的大叔 */q.hip=.012+c2*-.016*mv;q.lean=-.06;q.hr=-s*.05*mv;q.ax=.17;q.bx=.13;q.ay=q.by=.56;q.az=-.36;q.bz=-.37;q.ao=q.bo=0;q.twist=s*.05*mv;q.hp=.02+c2*.03*mv;q.hp+=.05;q.lid=.48;q.ba=.14;q.bh=-.1;q.mu=-.14}
 if(m==='sneak'){/* 踮脚：膝盖抬高，两只手垂在胸前 */q.hip=-.045+c2*-.03*mv;q.lean=.2;q.hp=-.14+c2*.04*mv;q.ax=.17;q.bx=.17;q.ay=.84+s*.07*mv;q.by=.84-s*.07*mv;q.az=.47;q.bz=.47;q.hr=s*.07*mv;q.twist=-s*.1*mv;q.lid=.42;q.ba=.12;q.bh=-.05;q.px=Math.sin(ph*1.9)*.8;q.mu=-.1;q.fp+=mv*.1}
 if(m==='run'){q.hip=.02+Math.abs(s)*.06*mv;q.lean=.2;q.hp=-.12;q.ax=.36;q.bx=.36;q.ay=.66+s*.1;q.by=.66-s*.1;q.az=.08-s*.32;q.bz=.08+s*.32;q.ao=q.bo=0;q.twist=s*.16;q.lid=.08;q.ba=-.15;q.bh=.3;q.mo=.18}
 if(m==='carry'){const k=o.load||0,w=o.w||0;/* 头顶东西：两手扶着帽子边，越多越吃力 */q.hip=-.02-k*.055+c2*-.014*mv;q.lean=-.03;q.hp=0;q.ax=.47;q.bx=.47;q.ay=1.42-k*.05+s*.02;q.by=1.42-k*.05-s*.02;q.az=.02;q.bz=.02;q.hr=-w*.1;q.side+=w*.03;q.lid=mix(.44,.12,k);q.ba=mix(.15,-.5,k);q.bh=mix(-.05,.5,k);q.mu=-.1*(1-k);q.mo=Math.max(0,k-.25)*.45;q.tooth=k>.35?1:0;q.mw=1+k*.35;q.py=.35;q.px=w*.8;q.red=k*.22;q.ft=.3}
 if(m==='chase'){q.hip=.02+Math.abs(s)*.07*mv;q.lean=.24;q.hp=-.16;q.ax=.34;q.ay=1.28+s*.07;q.az=.16;q.ao=0;q.bx=.4;q.by=.66-s*.1;q.bz=.1+s*.34;q.bo=0;q.twist=s*.18;q.ba=1;q.bh=-.2;q.lid=.12;q.mo=.55+.14*c2;q.tooth=1;q.mw=1.25;q.red=.45;q.mu=-.25}
 if(m==='panic'){q.hip=.03+Math.abs(s)*.09;q.lean=.02;q.ax=.5;q.bx=.5;q.ay=1.3+Math.sin(ph*PI*6)*.26;q.by=1.3-Math.sin(ph*PI*6)*.26;q.az=q.bz=.12;q.hr=s*.14;q.lid=-.05;q.eye=1.2;q.ps=.5;q.ba=-.6;q.bh=.9;q.mo=1;q.mw=1.15;q.red=1;q.mu=.5+.2*Math.sin(ph*40)}
 return q}
const P_=(o)=>({...BASE,...o});
export const idle=(t,o={})=>P_({hip:-.008+Math.sin(t*2.2)*.008,hr:Math.sin(t*.9)*.03,...o});
/* 小偷站着等：手指扭来扭去、东张西望 */
export const thiefIdle=(t,dir)=>P_({yaw:dir*.55,hip:-.03+Math.sin(t*3)*.01,lean:.1,ax:.1,bx:.09,ay:.82+Math.sin(t*9)*.012,by:.83-Math.sin(t*9)*.012,az:.45,bz:.46,ao:0,bo:0,hy:Math.sin(t*1.3)*.5,px:Math.sin(t*1.3+.3)*1.1,lid:.46,ba:.14,bh:-.08,mu:-.12});
export const carryIdle=(t,dir,k,w)=>{const q=loco('carry',0,0,dir,{load:k,w});q.yaw=dir*.5;q.hip+=Math.sin(t*(5+k*9))*.006*(1+k*2);q.ax+=Math.sin(t*23)*.004*k;return q};
/* 动手脚：半蹲，手忙个不停，偷笑 */
export const rig=(t,dir,hi=0)=>P_({yaw:dir*2.35,hip:-.09+Math.abs(Math.sin(t*9))*.018,lean:.34-hi*.3,ax:.13,bx:.13,ay:.62+hi*.35+Math.sin(t*26)*.06,by:.62+hi*.35-Math.sin(t*26)*.06,az:.5,bz:.5,hp:.12,hy:-dir*.5+Math.sin(t*5)*.25,hr:Math.sin(t*13)*.05,mu:-.08,lid:.52,ba:.2,px:-dir*.8,fx:.2,gx:.2,ft:.4});
/* 扮成画里的人：两种姿势 */
export const statue=(k)=>k?P_({yaw:.28,hy:.25,hp:-.16,ax:.36,ay:.5,az:.16,ao:0,bx:.16,by:1.1,bz:.48,bo:0,lid:.47,ba:.15,bs:.5,px:.7,fz:.1,gz:-.04,fx:.17,gx:.15,mu:-.05,lean:-.07}):P_({yaw:-.3,hy:-.2,hp:-.2,ax:.12,ay:.72,az:.42,ao:1,bx:.42,by:.56,bz:-.06,bo:0,lid:.48,ba:.18,px:-.6,gz:.1,fx:.15,gx:.16,mu:-.08,lean:-.09});
export const climb=(ph,o={})=>{const s=Math.sin(ph*PI*2),a=sm(s*.5+.5),b=1-a;return P_({yaw:PI*.94,hip:.0,lean:.06,ax:.27,bx:.27,ay:mix(.86,1.3,a),by:mix(.86,1.3,b),az:.4,bz:.4,ao:0,bo:0,fy:mix(.02,.27,b),gy:mix(.02,.27,a),fz:.16,gz:.16,fx:.14,gx:.14,ft:.1,side:s*.03,hr:-s*.07,hp:-.25,...o})};
export const sit=(t,o={})=>P_({yaw:-.92,hip:-.02,fy:.3,gy:.3,fz:.4,gz:.4,fx:.13,gx:.13,fp:.35+.1*Math.sin(t*2.4),gp:.35-.1*Math.sin(t*2.4),ft:.25,ax:.44,bx:.44,ay:.66,by:.66,az:.22,bz:.22,ao:0,bo:0,lean:-.16,hp:.1,lid:.5+.03*Math.sin(t*.7),ba:.14,bh:-.1,mu:-.14,hr:Math.sin(t*.5)*.05,kf:12,...o});
/* 眩晕 */
export const dizzy=(t)=>P_({hr:Math.sin(t*5)*.22,hy:Math.cos(t*5)*.25,side:Math.sin(t*5)*.05,lid:.35,eye:1.08,ps:.6,px:Math.cos(t*8)*.9,py:Math.sin(t*8)*.9,mo:.22,ba:-.4,bh:.2,ax:.46,bx:.46,ay:.6+Math.sin(t*5)*.06,by:.6-Math.sin(t*5)*.06,fx:.19,gx:.19});
