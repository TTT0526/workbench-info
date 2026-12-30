/* ---------- 画面质感 ----------
   电影那样的色调曲线、每个模型自己算缝隙里的阴影、暖光冷影、东西和地面接触的地方压暗。
   阴影在载入时算进颜色里，跑起来不多花手机的力气。 */
R.toneMapping=T.CustomToneMapping;R.toneMappingExposure=.98;const ao7=T.ao7;
{const g0=geo;geo=function(f){const g=g0(f),t=performance.now();ao7(g);window.AO7=(window.AO7||0)+performance.now()-t;return g};const b0=bakeP;bakeP=async function(...a){const r=await b0(...a);try{ao7(r.F[0],.8)}catch(e){}return r}}
/* 树、房子、石头脚下的地面压暗一圈 */
function gao7(I){if(!I.gd||!I.col)return;const g=I.gd[1],P=g.attributes.position,C=g.attributes.color,S_=3,m=new Map();for(const c of I.col){if(!(c.r>.2)||c.k==='r_')continue;const x=c.x-I.x,z=c.z-I.z,R_=c.r+2.2;for(let i=Math.floor((x-R_)/S_);i<=(x+R_)/S_;i++)for(let j=Math.floor((z-R_)/S_);j<=(z+R_)/S_;j++){const k=i+','+j;m.has(k)?m.get(k).push([x,z,c.r]):m.set(k,[[x,z,c.r]])}}
 for(let i=0;i<P.count;i++){if(P.getY(i)<.1)continue;const x=P.getX(i),z=P.getZ(i),L=m.get(Math.floor(x/S_)+','+Math.floor(z/S_));if(!L)continue;let o=0;for(const[a,b,r]of L){const d=Math.hypot(x-a,z-b)-r;if(d<2.2)o=Math.max(o,(1-Math.max(0,d)/2.2)**1.4)}if(o>0){const k=1-o*.46;C.setXYZ(i,C.getX(i)*k,C.getY(i)*k,C.getZ(i)*(k+o*.05))}}C.needsUpdate=true}
