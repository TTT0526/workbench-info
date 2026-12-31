"""滚大球：院子和拦路的车。只改商业版。"""
def view(s,rp):
    js=open('app-tools/ballyard.js',encoding='utf-8').read()
    s=rp(s,"let gnd=null,LN=0;",js+"let gnd=null,LN=0;")
    s=rp(s,"function build(i){PLN=i;","function build(i){YD=[];GRD=null;PLN=i;")
    # 哪几块街区放院子：近的小，远的大
    a="for(let x=-4;x<5;x++)for(let z=-4;z<5;z++){const w=Math.max(Math.abs(x),Math.abs(z)),k="
    s=rp(s,a,"const YC={};{const pk=(w,n,q)=>{for(let i=0,g=0;i<n&&g<200;g++){const x=Math.floor(Math.random()*(w*2+1))-w,z=Math.floor(Math.random()*(w*2+1))-w;if(Math.max(Math.abs(x),Math.abs(z))!==w||YC[x+','+z]!=null)continue;YC[x+','+z]=q;i++}};pk(1,3,0);pk(2,3,0);pk(2,3,1);pk(3,3,1);pk(3,3,2);pk(4,3,2)}\n  "+a)
    s=rp(s,"if(k==='giant'||k==='mega')huge(k,x*PITCH,z*PITCH,P);","const yq=YC[x+','+z];if(yq!=null)yardB(x*PITCH,z*PITCH,yq,P);else if(k==='giant'||k==='mega')huge(k,x*PITCH,z*PITCH,P);")
    # 补空地的时候别补进关着的院子
    s=rp(s,"for(let k=0;k<n;k++)tryAdd(rnd(ks),off_(),off_());","for(let k=0;k<n;k++){const x=off_(),z=off_();if(!inY(x,z))tryAdd(rnd(ks),x,z)}")
    # 出生：单机从一个小院子前面开始，一眼就看到车
    s=rp(s,"const sp=[];for(let i=0;i<400&&sp.length<5;i++)","const y0=!NB&&!T_&&YD.length?rnd(YD.filter(y=>y.q===0)):null,sp=y0?[[y0.x+(Math.random()-.5)*2,y0.z+y0.hd+(W>H?4.9:7.2)]]:[];YLOG=null;for(let i=0;i<400&&sp.length<5;i++)")
    s=rp(s,"const my=sp.pop();if(!T_){[ME.x,ME.z]=my;respawnNear(ME);snap=1}","const my=y0?sp.shift():sp.pop();if(!T_){[ME.x,ME.z]=my;respawnNear(ME,y0?.2:1);ME.a=Math.PI;snap=1}")
    s=rp(s,"function respawnNear(b){for(let i=0;i<30;i++){let ok=true;const x=b.x+(Math.random()-.5)*20,z=b.z+(Math.random()-.5)*20;","function respawnNear(b,w=1){for(let i=0;i<60;i++){let ok=true;const x=b.x+(Math.random()-.5)*20*w,z=b.z+(Math.random()-.5)*20*w*(w<1?.5:1);if(inY(x,z,b.r+1))continue;")
    s=rp(s,"let ok=BS.every(q=>q===b||q.out>0||","let ok=!inY(x,z,b.r+1)&&BS.every(q=>q===b||q.out>0||")
    # 撞车、吃车
    s=rp(s,"b.stuck+=dt;if(b.me&&vn>spd(b)*.55&&bumpT<=0){","b.stuck+=dt;if(o.yd&&vn>spd(b)*.35&&(!b.me||bumpT<=0))yBump(b,o,px,pz);else if(b.me&&!o.wl&&vn>spd(b)*.55&&bumpT<=0){")
    s=rp(s,"if(o.sz>b.r*.07)stick(b,o);b.cnt[o.d.n]=","if(o.yd)yOpen(b,o);if(o.sz>b.r*.07)stick(b,o);b.cnt[o.d.n]=")
    # 刚开院子的那一下，字留给它
    s=rp(s,"b.fev=[0,5,7,9][lv];const Q=","b.fev=[0,5,7,9][lv];const big=YLOG&&t-YLOG.t1<1.7?()=>{}:window.bigB_;const Q=");s=rp(s,"let bumpT=0,nmT=0;","let bumpT=0,nmT=0;window.bigB_=(a,b)=>big(a,b);")
    # 吃掉车的那一下，别的小字让开
    s=rp(s,"const num=(v,x,y,z,c='#fff',l=1)=>{","const yQ=()=>YLOG&&t-YLOG.t1<1.5&&t>=YLOG.t1,num=(v,x,y,z,c='#fff',l=1)=>{if(yQ())return;")
    s=rp(s,"bam=(s,x,y,z,k=0)=>{","bam=(s,x,y,z,k=0)=>{if(yQ())return;")
    s=rp(s,"if(ME.cb>4&&ME.out<=0){const[x,y]=scr(","if(ME.cb>4&&ME.out<=0&&!yQ()){const[x,y]=scr(")
    # 吃掉的车和树篱不再长回来
    s=rp(s,"if(!o||!o.off||o.fly||o.sz<.5||","if(!o||!o.off||o.yd||o.wl||o.fly||o.sz<.5||")
    s=rp(s,"if(!o||!o.off||o.fly||Math.hypot(o.x-ME.x,o.z-ME.z)<ME.r*3+6","if(!o||!o.off||o.yd||o.wl||o.fly||Math.hypot(o.x-ME.x,o.z-ME.z)<ME.r*3+6")
    # 道具、宝箱不掉进关着的院子
    s=rp(s,"pus.push({k:rnd(PUK),x:cl(ME.x+Math.cos(a)*d,6-HALF,HALF-6),z:cl(ME.z+Math.sin(a)*d,6-HALF,HALF-6),t:0})","const x=cl(ME.x+Math.cos(a)*d,6-HALF,HALF-6),z=cl(ME.z+Math.sin(a)*d,6-HALF,HALF-6);if(inY(x,z))puT=.3;else pus.push({k:rnd(PUK),x,z,t:0})")
    s=rp(s,"if(Math.hypot(x-ME.x,z-ME.z)>ME.r*5+6)break}","if(Math.hypot(x-ME.x,z-ME.z)>ME.r*5+6&&!inY(x,z))break}")
    s=rp(s,"  if(!tut)mstT();","  if(!tut){mstT();yTick(dt)}")
    s=rp(s,"c.g.rotation.y=ti?.35:b.a;","c.g.rotation.y=ti?.35:b.a;if(b.wob>0){b.wob-=dt;c.g.rotation.z=Math.sin(b.wob*24)*b.wob*.55}else if(c.g.rotation.z)c.g.rotation.z=0;")
    # 只有挡过你、现在吃得下的那一辆，才在边上指一下
    s=rp(s,"if(king)ic(king.x,king.z,'👑'","if(GRD&&GRD.s>1&&!GRD.o.off)ic(GRD.o.x,GRD.o.z,GRD.o.d.e,'#4ac85a','吃得下了');if(king)ic(king.x,king.z,'👑'")
    s=rp(s,"for(const q of tors){ox.font='13px sans-serif'","if(GRD&&!GRD.o.off){ox.font='14px sans-serif';ox.fillStyle='#000';ox.fillText(GRD.o.d.e,X(GRD.o.x),Y(GRD.o.z)+5)}for(const q of tors){ox.font='13px sans-serif'")
    # 结算
    s=rp(s,"<div><span>粘掉整张地图的</span>","${yLine()}<div><span>粘掉整张地图的</span>")
    s=rp(s,"R.querySelector('.cmp').textContent=cmp(sz);R.querySelector('.sts').innerHTML=[0,1,2]","R.querySelector('.cmp').textContent=sz>=P.go[2]&&p>1?'大小够三颗星了，下次抢第一':cmp(sz);R.querySelector('.sts').innerHTML=[0,1,2]")
    s=rp(s,"window.G={get NB(){return NB},","window.G={get YD(){return YD},get GRD(){return GRD},get YLOG(){return YLOG},yNeed,inY,get NB(){return NB},")
    s=rp(s,"const SFX={pop:","const SFX={bell(k){const f=k?1180:940;for(const[d,m]of k?[[0,1],[.13,1.33]]:[[0,1],[.16,.84]]){beep(f*m,.42,'sine',.1,d);beep(f*m*2.02,.26,'sine',.045,d)}noise(.06,2600,.05,2)},pop:")
    return s
