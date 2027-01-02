/* 铁水壶：乌云最爱铁 */
import {P_,gather,clear,zap,smoke,drop,numb,cough,rnd,sm,cl,H2} from './kit.js';
export default{name:'天打雷劈',line:'「铁水壶又怎样，我没错。」',*play(g){const T=g.task,it=g.its.iron,W=g.W;gather(g,g.P.x+.15,2.95,g.P.z-.1,1.7);yield*T.pour(g,1.75,t=>({py:t>1.15?.9:-.3,px:t>1.15?0:.5,hp:t>1.25?-.12:.12}));
 /* 安静的一下 */it.pz=1;g.to(it,'tilt',.1,.2);g.snd('rumble',{v:.5});g.shot({w:g.fw(1.75),y:1.35,x:g.P.x+.3},9);yield*g.hold(.42,()=>P_({bx:.24,by:.84,bz:.42,bo:.1,py:.1,px:-.5,hy:-.35,lid:.5}),14);
 g.to(g.P,'y',.42,.1,'out');g.shot({w:g.fw(2.15),y:1.5},14);const p=()=>g.its.iron;yield*zap(g,1.5,()=>p().x,()=>p().y+.05,()=>p().z,{f:()=>({bx:.5,by:1.3,bz:.25,bo:.1})});
 W.scorch=0;g.P.black=1;it.burn=1;g.P.hat=.9;g.P.hatR=.5;smoke(g,7);yield*g.hold(.34,t=>P_({ax:.6,bx:.55,ay:1.1,by:1.25,bz:.2,ao:2,bo:.1,fx:.28,gx:.28,eye:1.2,lid:0,ps:.4,hat:.9,hatR:.5,mu:.9,black:1}),30);
 g.fall(it,{vx:-1.7,vy:1.2,vz:.9,hit:'clink',fl:.14});g.hand=null;yield*drop(g,0,()=>({black:1,hat:.85,hatR:.9,mu:.6}));clear(g);g.shot({w:g.fw(1.45),y:1.42,x:g.P.x+.12},3);
 let th=0;yield*g.hold(1.25,(t,u)=>{th+=.016;if(Math.random()<.14)smoke(g,1);return numb(t,{black:1,hat:.85*(1-sm(t/.9)),hatR:.9-.68*sm(t/.9)+Math.sin(t*9)*.35*(1-sm(t/.9)),mu:.35,hy:-.3,px:-.4})},16);g.snd('plop',{v:.5});yield*cough(g,{black:1,hatR:.22,hy:-.35});yield*g.hold(.7,t=>{if(Math.random()<.1)smoke(g,1);return numb(t+.4,{black:1,hatR:.22,mu:.2,hy:-.35,px:-.5})},12)}};
