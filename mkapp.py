# 由现在的七个游戏生成商业版（app/）。原本的七个文件夹只读不改，朋友测试用的链接永远照旧。
import os,shutil,re,json
GS=['gary','gary-stall','gary-zombie','gary-ball','gary-cards','gary-chess','gary-gate'];OUT='app';VER=3
R=lambda f:open(f,encoding='utf-8').read()
def W(f,s):
    os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf-8').write(s)
def rp(s,a,b,n=1):
    assert s.count(a)==n,(a[:90],s.count(a));return s.replace(a,b)
if os.path.isdir(OUT):shutil.rmtree(OUT)
for g in GS:shutil.copytree(g,f'{OUT}/{g}',ignore=shutil.ignore_patterns('sw.js','manifest.json'))
for f in os.listdir('app-src'):
    if os.path.isdir('app-src/'+f):shutil.copytree('app-src/'+f,OUT+'/'+f)
    elif f!='firebase-rules.json':shutil.copy2('app-src/'+f,OUT+'/'+f)
# 每个游戏的页面
for g in GS:
    p=f'{OUT}/{g}/index.html';s=R(p)
    if g=='gary':# 软衣摆和披风
        s=rp(s,"P.mixer.update(dt);motion(dt);","P.mixer.update(dt);motion(dt);P.mixer.late(rig,st==='run'&&rideT<=0?gary.position.y:rideT>0?-99:0);")
        s=rp(s,"h.cape('hero')",'h.cape()')
        s=rp(s,"c.shell.visible=false;H.add(c.shell);sh(c.shell)}","c.shell.visible=false;c.shell.userData.cloth='skirt';H.add(c.shell);sh(c.shell)}")
        s=rp(s,"+Math.sin(x*11)*.035*v)}e.geometry.computeVertexNormals();return e}","+Math.sin(x*11)*.035*v)}e.geometry.computeVertexNormals();e.userData.cloth='cape';return e}")
    i=s.index('<script');s=s[:i]+'<script src="../app.js"></script>\n<link rel="stylesheet" href="../app.css">\n<link rel="stylesheet" href="../ui.css">\n'+s[i:]
    s=re.sub(r'<link rel="manifest"[^>]*>','<link rel="manifest" href="../manifest.json">',s)
    s=re.sub(r"register\('sw\.js'(,\{updateViaCache:'none'\})?\)","register('../sw.js',{scope:'../',updateViaCache:'none'})",s)
    s=re.sub(r"^if\(LS\.get\('g3save'\)\).*$",'',s,flags=re.M)
    if g=='gary':
        s=rp(s,'function daily(){if(S.day===TODAY)return;','function daily(){if(S.day===TODAY||!S.bs&&!best)return;')
    if g=='gary-chess':s=rp(s,'if(S.n&&!S.v2)','if(0)')
    if g=='gary-gate':
        s=rp(s,"tut:0,hero:'knight'","tut:0,hero:'gary'");s=rp(s,"S.hero==='dino'?'bers':'knight'","S.hero==='dino'?'bers':'gary'")
        s=rp(s,'<script src="../gary/music.js"></script>','<script src="../gary/music.js"></script>\n<script src="../gary/how.js"></script>')
        s=rp(s,'function finish(){const w=B.over>0,o=pay(B)','function finish(){const w=B.over>0,o=pay(B);setTimeout(()=>APP.gate(Math.min(150,(w?45:25)+(B.wv||0)*6)),900);const _x=0')
        s=rp(s,"const _x=0,cp=B.cp","const cp=B.cp")
        s=rp(s,"const save=()=>LS.set(SK,JSON.stringify(S));","const save=()=>LS.set(SK,JSON.stringify(S));HOW.bind({S,sk:SK,save,pay(n){S.bank+=n}});")
    # 上架版不放「背带裤小子」：跑酷、滚大球拿掉，合成牌和自走棋换成原创的街舞小子
    if g=='gary':s,n=re.subn(r"\{k:'idol',n:[^}]*\},",'',s);assert n==1
    if g=='gary-ball':s,n=re.subn(r"\{k:'idol',n:.*?b:\{[^}]*\}\},",'',s);assert n==1
    if g in('gary-cards','gary-chess'):
        s=s.replace('背带裤小子','街舞小子').replace('🏀','🪩');s=rp(s,'o.material.color.setHex(0x9b9ba2)','o.material.color.setHex(0x1fa7b8)')
    if g=='gary-chess':
        s=rp(s,"a:['运球'","a:['丢迪斯科球'");s=rp(s,"col:{shirt:0xf4f6fa,shoe:0xf4f6fa},f(t){t.bib(0x31405e,0x253250);","col:{shirt:0x7a3fd0,shoe:0xffd23a},f(t){");s=rp(s,'SP(.66,0xf08030,.6)','SP(.66,0xc9d6ff,.12)')
    s=re.sub(r'"three":"[^"]*three\.module\.min\.js"','"three":"../fx.js"',s)
    W(p,s)
# 共用文件
p=f'{OUT}/gary/how.js';s=R(p)
s=rp(s,"'gidle1','gchess1'],need=","'gidle1','gchess1','ggate1'],need=")
s=rp(s,'function xp(n,md,rn=1){if(!CX||!(n>0))return;','function xp(n,md,rn=1){if(!CX||!(n>0))return;n=APP.xp(n,rn);')
s=rp(s,"if(CX.snd)CX.snd()}CX.save();chip()}","if(CX.snd)CX.snd()}CX.save();chip();for(const h of APP.up(b.l,L.l))xSay(h,0,3600)}")
s=rp(s,"window.HOW={R,open,modes,","window.HOW={R,open,modes,bind(c){CX=c},info(){const L=lvOf(all().x);return{l:L.l,x:L.x,n:L.n,t:ttl(L.l)[2]}},need(l){let n=0;for(let i=1;i<l;i++)n+=need(i);return Math.max(0,n-all().x)},")
s=rp(s,"GMT=['nav.gms','这些是我其他的游戏，点了就能去。']","GMT=['.aHome','点这里回<b>街上</b>。每个游戏都有自己的故事！']")
n0=len(s);s=re.sub(r"(\nrun:\{hi:\[.*?\],home:)\[.*?GMT\]\}",r"\1[['.aHome','跑得不错！点这里回<b>街上</b>，还有六个地方可以玩。']]}",s,count=1);assert len(s)<n0
s=s.replace('HWT,GMT]','GMT]')
s=s.replace('六个游戏','所有游戏')
s=rp(s,'if(!seen(g)&&c.fresh){calm(',"if(APP.first&&g==='run'){const t=setInterval(()=>{if((APP.hub().gf||{}).run){clearInterval(t);mark(g)}},700)}else if(APP.first&&c.fresh){calm(c.home,()=>{mark(g);mark(g+'_w');c.onTut()})}else if(!seen(g)&&c.fresh){calm(")
s=rp(s,'chip();intro(g,c);return e}','chip();APP.tidy();intro(g,c);return e}')
W(p,s)
p=f'{OUT}/gary/acct.js';s=R(p)
s=rp(s,"const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}}};","const ls=APP.raw;")
s=rp(s,"const KEYS=['g3save','gpsave','gstall1','gzombie1','gball1','gidle1','gchess1']","const KEYS=['gpsave','gstall1','gzombie1','gball1','gidle1','gchess1','ggate1','ahub']")
s=rp(s,"await path('/'+k)","await path('/a_'+k)");s=rp(s,"await path('/'+k+'/t')","await path('/a_'+k+'/t')");s=rp(s,"'/save/'+A.uid+'/'+k+'.json","'/save/'+A.uid+'/a_'+k+'.json")
s=rp(s,"const l=pack(k),r=c[k];","const l=pack(k),r=c['a_'+k];")
s=rp(s,"const NM={g3save:'跑酷',","const NM={ahub:'钱包',ggate1:'守城',")
s=rp(s,"function info(k,d){const o=J(d)","function info(k,d){const r=info0(k,d);r.t=r.t.replace(/^0 橘子，?/,'')||'玩过';return r}\nfunction info0(k,d){const o=J(d)")
s=rp(s,"if(k==='gball1')return","if(k==='ahub')return{t:`${n(s.w)} 橘子`,triv:(s.w||0)<=600&&Object.keys(s.gf||{}).length<2};if(k==='ggate1')return{t:`第 ${(+s.lv||0)+1} 关`,triv:!(s.lv>1)};\n  if(k==='gball1')return")
s=rp(s,"else if(!g&&navigator.onLine!==false)open();","")
s=rp(s,"if(nav){btn=","if(0){btn=")
s=rp(s,'<button class="gaL gaO">退出账号</button>','<button class="gaL gaO">退出账号</button><button class="gaL gaD">删除账号</button>')
s=rp(s,"q('.gaO').addEventListener('click',out);","q('.gaO').addEventListener('click',out);q('.gaD').addEventListener('click',wipe);")
s=rp(s,"/* 界面 */","""/* 删除账号：云端进度、排行榜纪录、登录资料全部删掉 */
let sure=0;async function wipe(){if(!sure){sure=1;q('.gaD').textContent='真的要删？再点一次';say('进度、橘子、排行榜纪录会全部删掉，找不回来');return}lock(1);busy=1;say('正在删除…');try{const t=await token();for(const n of['lb2','lb3','lb4','lb5','lb6','lb7'])await req(DB+'/'+n+'/'+A.uid+'.json?auth='+encodeURIComponent(t),{method:'DELETE'});await req(DB+'/save/'+A.uid+'.json?auth='+encodeURIComponent(t),{method:'DELETE'});await req('https://identitytoolkit.googleapis.com/v1/accounts:delete?key='+KEY,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({idToken:t})});const set={};for(const k of KEYS)set[k]=null;ls.set('gaccP',JSON.stringify({set,acc:null}));location.href=location.pathname.replace(/gary[^/]*\\/$/,'')}catch(e){sure=0;busy=null;lock(0);say(e.net?'连不上网络，等一下再试':'没删成功，退出后重新登录再试一次')}}
/* 界面 */""")
s=s.replace('六个游戏通用','所有游戏通用').replace('六个游戏共用一个号','所有游戏共用一个号').replace('../gary-privacy.html','https://ttt0526.github.io/workbench-info/gary-privacy.html')
W(p,s)
# 离线：先存首页和第一个游戏，其他的在背景慢慢存
F=[]
for d,_,fs in os.walk(OUT):
    for f in fs:F.append(os.path.relpath(os.path.join(d,f),OUT).replace(os.sep,'/'))
F.sort();core=[f for f in F if '/' not in f or f.startswith('ui/') or f.startswith('gary/') and f not in('gary/xiaoliu.glb','gary/ballball.glb')]
s=R('app-src/sw.js').replace('__V__',str(VER)).replace('__CORE__',json.dumps(['./']+[f for f in core if f!='sw.js'])).replace('__REST__',json.dumps([f for f in F if f not in core]+[g+'/' for g in GS]))
W(f'{OUT}/sw.js',s)
print('ok',len(F),'个文件')
