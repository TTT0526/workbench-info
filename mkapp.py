# 由现在的七个游戏生成商业版（app/）。原本的七个文件夹只读不改，朋友测试用的链接永远照旧。
import os,sys,shutil,re,json
sys.path.insert(0,'app-tools');sys.dont_write_bytecode=True
import coop,ballnet,runnet,chessnet,stallnet,pics,bigmap,cardsbuild,land,stallscene,zombiescene,zombieguns,zombieboss
GS=['gary','gary-stall','gary-zombie','gary-ball','gary-chess','gary-gate'];OUT='app';VER=16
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
# 减过面的角色模型：轮廓一样，手机少算六成
for f in os.listdir('app-src/glb'):shutil.copy2('app-src/glb/'+f,f'{OUT}/gary/{f}')
shutil.rmtree(OUT+'/glb')
cardsbuild.build(OUT+'/gary-cards')
_p=OUT+'/gary-cards/game.js';_s=open(_p,encoding='utf-8').read();_s=_s.replace('function geo(f){','{const g0=geo;geo=function(f){return T.ao7(g0(f))}}\nfunction geo(f){',1).replace('async function bakeP(','{const b0=bakeP;bakeP=async function(...a){const r=await b0(...a);try{T.ao7(r.F[0],.8)}catch(e){}return r}}\nasync function bakeP(',1);open(_p,'w',encoding='utf-8').write(_s)
import seabuild
seabuild.build(OUT+'/gary-sea')
# 每个游戏的页面
for g in GS:
    p=f'{OUT}/{g}/index.html';s=R(p)
    if g=='gary':# 软衣摆和披风
        s=rp(s,"P.mixer.update(dt);motion(dt);","P.mixer.update(dt);motion(dt);P.mixer.late(rig,st==='run'&&rideT<=0?gary.position.y:rideT>0?-99:0);")
        s=rp(s,"rideT>0?-99:0);if(P.hats","rideT>0?-99:0);GLOW.tick(dt,rig.visible&&gary.visible&&OUT[cur('out')]?OUT[cur('out')].x:'',gary.position,rideT>0?-99:0,st==='run',innerHeight*R.getPixelRatio()/(2*Math.tan(cam.fov*Math.PI/360)));if(P.hats")
        s=rp(s,"import {GLTFLoader} from './GLTFLoader.js';","import {GLTFLoader} from './GLTFLoader.js';\nimport {makeGlow} from '../glow.js';")
        s=rp(s,"gary.add(rig);scene.add(gary);","gary.add(rig);scene.add(gary);const GLOW=makeGlow();scene.add(GLOW.g);")
        s=rp(s,"h.cape('hero')",'h.cape()')
        s=rp(s,"c.shell.visible=false;H.add(c.shell);sh(c.shell)}","c.shell.visible=false;c.shell.userData.cloth='skirt';H.add(c.shell);sh(c.shell)}")
        s=rp(s,"+Math.sin(x*11)*.035*v)}e.geometry.computeVertexNormals();return e}","+Math.sin(x*11)*.035*v)}e.geometry.computeVertexNormals();e.userData.cloth='cape';return e}")
    i=s.index('<script');s=s[:i]+'<script src="../app.js"></script>\n<script src="../tips.js"></script>\n<link rel="stylesheet" href="../app.css">\n<link rel="stylesheet" href="../ui.css">\n<link rel="stylesheet" href="../land.css">\n'+s[i:]
    s=re.sub(r'<link rel="manifest"[^>]*>','<link rel="manifest" href="../manifest.json">',s)
    s=re.sub(r"register\('sw\.js'(,\{updateViaCache:'none'\})?\)","register('../sw.js',{scope:'../',updateViaCache:'none'})",s)
    s=re.sub(r"^if\(LS\.get\('g3save'\)\).*$",'',s,flags=re.M)
    if g=='gary':
        s=rp(s,'function daily(){if(S.day===TODAY)return;','function daily(){if(S.day===TODAY||!S.bs&&!best)return;')
    s=s.replace('https://ttt0526.github.io/workbench-info/gary-ball/','https://ttt0526.github.io/workbench-info/app/')
    if g=='gary-chess':s=rp(s,'if(S.n&&!S.v2)','if(0)')
    if g=='gary-gate':
        s=rp(s,"tut:0,hero:'knight'","tut:0,hero:'gary'");s=rp(s,"S.hero==='dino'?'bers':'knight'","S.hero==='dino'?'bers':'gary'")
        s=rp(s,'<script src="../gary/music.js"></script>','<script src="../gary/music.js"></script>\n<script src="../gary/how.js"></script>')
        s=rp(s,'function finish(){const w=B.over>0,o=pay(B)','function finish(){const w=B.over>0,o=pay(B);setTimeout(()=>APP.gate(Math.min(150,(w?45:25)+(B.wv||0)*6)),900);const _x=0')
        s=rp(s,"const _x=0,cp=B.cp","const cp=B.cp")
        i=s.index('/* ---------- 规则');j=s.index('/* ---------- 图标');import gatelvl;s=s[:i]+gatelvl.rules(coop.rules(s[i:j],rp),rp)+s[j:];s=gatelvl.view(coop.view(s,rp),rp)
        s=rp(s,"const save=()=>LS.set(SK,JSON.stringify(S));","const save=()=>LS.set(SK,JSON.stringify(S));HOW.bind({S,sk:SK,save,pay(n){S.bank+=n}});")
    if g=='gary-ball':import ballyard;s=ballyard.view(ballnet.view(bigmap.view(s,rp),rp),rp);s=rp(s,"if(st!=='play'||paused||J.on)return;const r=app","if(st!=='play'||paused)return;/* 换一根手指也接得上，切出去再回来不会卡住 */const r=app")
    if g=='gary':s=runnet.view(s,rp);import wardrobe;s=wardrobe.view(s,rp);import runfeel;s=runfeel.view(s,rp);import runsum;s=runsum.view(s,rp)
    if g=='gary-chess':s=chessnet.view(s,rp);import chessles;s=chessles.view(s,rp)
    if g=='gary-stall':s=stallnet.view(s,rp)
    import didhook;s=didhook.view(g,s,rp)
    # 上架版不放「背带裤小子」：跑酷、滚大球拿掉，合成牌和自走棋换成原创的街舞小子
    if g=='gary':s,n=re.subn(r"\{k:'idol',n:[^}]*\},",'',s);assert n==1
    if g=='gary-ball':s,n=re.subn(r"\{k:'idol',n:.*?b:\{[^}]*\}\},",'',s);assert n==1
    if g=='gary-chess':
        s=s.replace('背带裤小子','街舞小子').replace('🏀','🪩');s=rp(s,'o.material.color.setHex(0x9b9ba2)','o.material.color.setHex(0x1fa7b8)')
    if g=='gary-chess':
        s=rp(s,"a:['运球'","a:['丢迪斯科球'");s=rp(s,"col:{shirt:0xf4f6fa,shoe:0xf4f6fa},f(t){t.bib(0x31405e,0x253250);","col:{shirt:0x7a3fd0,shoe:0xffd23a},f(t){");s=rp(s,'SP(.66,0xf08030,.6)','SP(.66,0xc9d6ff,.12)')
    s=re.sub(r'"three":"[^"]*three\.module\.min\.js"','"three":"../fx.js"',s)
    # 好友：守城没有账号文件，一起补上
    if 'acct.js"></script>' in s:s=re.sub(r'(<script src="[^"]*acct\.js"></script>)',r'\1\n<script src="../social.js"></script>',s,count=1)
    else:s=rp(s,'<script src="../gary/how.js"></script>','<script src="../gary/how.js"></script>\n<script src="../gary/acct.js"></script>\n<script src="../social.js"></script>')
    assert 'social.js' in s
    s=pics.view(g,s,rp);s=land.view(g,s,rp)
    if g=='gary-zombie':s=rp(s,'grp=(...a)=>{const g=new T.Group();g.add(...a);return g}','grp=(...a)=>{const g=new T.Group();if(a.length)g.add(...a);return g}')
    if g in('gary-ball','gary-chess','gary-gate'):s=rp(s,'function geo(f){','{const g0=geo;geo=function(f){return T.ao7(g0(f))}}\nfunction geo(f){')
    if g=='gary-chess':s=rp(s,'async function bakeP(','{const b0=bakeP;bakeP=async function(...a){const r=await b0(...a);try{T.ao7(r.F[0],.8)}catch(e){}return r}}\nasync function bakeP(')
    if g=='gary-stall':s=stallscene.view(s,rp);import stallticket;s=stallticket.view(s,rp)
    if g=='gary-zombie':s=zombieboss.view(zombieguns.view(zombiescene.view(s,rp),rp),rp);import zombietrain;s=zombietrain.view(s,rp)
    W(p,s)
TOPR="""top:{n:'陀螺大战',goal:'让对手的陀螺先停下来，或是把他撞出场。先拿 3 分就赢。',
 op:[['👆','按住再放手','白圈跟绿圈一样大时放手，发射最有力'],['👉','拖屏幕','往哪拖，陀螺就往哪跑'],['⚡','点「冲」','冲过去撞他，他的转速就掉'],['💨','往旁边拖再点「冲」','闪开他这一撞，闪成功怒气涨得快'],['⭐','点紫色的键','怒气满了放绝招，每颗陀螺都不一样']],
 ru:[['🎯','对手停了得 1 分，被撞出场得 2 分。每回合都能换一颗陀螺'],['🚪','场边有三个缺口，地上画着红色箭头，别被推过去'],['🎬','每回合不一样：第 2 回合抢道具，第 3 回合缺口会转，第 4 回合起是决胜回合'],['⭐','三颗星：赢一颗，不让他得分一颗，把他撞出场一颗'],['🔄','金克木，木克土，土克水，水克火，火克金。克到他，撞起来更痛'],['🔨','上盖、核心、脚可以自己换，搭好存起来'],['📅','每天来领橘子，连续来越领越多'],['⬆️','橘子可以升级陀螺，也可以买新的'],['🏠','每 5 关有一个大王，打赢就开新场地']],
 inf:'转速不会见底，对手一个接一个来，想打几个就打几个。',wild:'五颗陀螺一起抢场，怒气涨得飞快，最后一颗留着的赢。',u:'颗'}"""
SEAR="""sea:{n:'橘子海大冒险',goal:'开船闯岛，打赢八个大王，找回被偷走的味道。',
 op:[['🕹️','左边拖','走路。一直跑会骑上大鹅'],['🥄','按「打」','按住会一直连招'],['💨','按「闪」','翻滚躲开。刚好躲开会变慢动作，下一击超痛'],['⚡','按住「气」','攒力，放开喷橘子光波。气满了可以变身']],
 ru:[['🔴','地上亮红圈，就是要打你了，快离开'],['🐱','救出来的伙伴可以随时换，每个人的招式不一样'],['⛵','有船以后可以开去十三座岛，也会遇到海盗船和大章鱼'],['🏁','赛车、灌篮、喷果汁、丢骰子，第一次赢会送装备'],['🏠','敲树和石头，回自己的岛盖房子，晚上守住橘子树'],['👑','打赢大王，就能变成他'],['❤️','倒下了会在附近醒来，东西都不会掉']],
 inf:'一波比一波强，每 5 波来一个大王，看你能撑几波。',wild:'一直变身，技能几乎不用等，敌人多一倍，打个痛快。',u:'波'}"""
SEAT="""sea:{hi:['嗨，我是 <b>Gary</b>！我的橘子船被抢了，人还被冲到一座小岛上。','跟我一起<b>出海</b>，把黄金大橘子抢回来！'],home:[['#go','按这里就<b>继续冒险</b>。'],['#bge','打到的<b>装备</b>在这里换，也可以强化。'],['#bac','各座岛的<b>比赛</b>在这里。'],LVT,MDT,GMT]}"""
PARR="""party:{n:'互坑大闯关',goal:'跑到终点，或者把金橘子放进篮子。一个世界五段路，加起来分数最高的是冠军。',
 op:[['🕹️','左下角圆圈','往哪推就往哪跑，推到圈边就是全速'],['🟢','按「跳」','跳过空隙。地上的白圈就是落点'],['🤸','空中再按一次「跳」','往前飞扑一截，扑到人等于推一下'],['🟠','按「推」','推开旁边的人。对方倒了会变成「举」，再按一下丢出去'],['🟡','黄色按钮','捡到问号箱才有：加速鞋、泡泡盾、变巨人、香蕉皮、大鹅']],
 ru:[['🍳','大锅荡开了再过，转棍扫来就跳'],['🚪','几扇门只有两扇是真的，撞撞看，也可以看别人先撞'],['🛝','滑梯会自己往前冲，左右闪开柱子'],['🧱','平地两边有护墙，自己走不会掉；要跳的地方才会掉'],['🌊','掉下去会倒数一下，回到最近的存档点（有拱门的地方）'],['⚡','黄色箭头加速，蘑菇会弹开，转盘带着你转，红圈快离开'],['🥇','第一名 5 分，第二名 3 分，第三名 2 分，最后也有 1 分'],['⭐','一个世界五段都跑完：第一名 3 颗星，第二名 2 颗，跑完就有 1 颗'],['🗺️','跑完一个世界，下一个世界就开；中途退出，下次可以接着比'],['👫','按「找朋友玩」：最多 4 个真人一起闯，空位电脑补，有人离开电脑会接着跑']],u:'分'}"""
PART="""party:{hi:['嗨，我是 <b>Gary</b>！海上搭了一条超长赛道，大家都来比。','先跑一张图试试，遇到什么我就教什么。'],home:[['#go','按这里就<b>开始大赛</b>：一个世界五段路，大约十分钟，中途退出下次可以接着比。'],['#wc','左右换角色，每个人<b>跑、跳、力气</b>都不一样。'],['#bmap','这里<b>选世界</b>：跑完一个，下一个就开。'],['#bnt','想跟真人比？按这里<b>叫好友</b>，最多 4 个人一起闯。'],LVT,GMT]}"""
FRUR="""fruit:{n:'果园消消乐',goal:'把三颗一样的水果连成一条线，就能收下。收齐上面写的就过关。',
 op:[['👆','滑一下，或点两颗','把旁边两颗换个位置。也可以点一颗，再点它旁边那颗'],['💡','按「提示」','告诉你能换哪里。不用钱，想按几次都行'],['🔨','按「敲一颗」','再点一颗水果，直接敲掉'],['🔄','按「洗一洗」','所有水果重新排一次']],
 ru:[['🐢','没有时间限制，想多久都可以'],['4️⃣','四颗连起来，会变出有箭头的水果，收下它就清掉一整条'],['💥','连成 L 或 T，会变出星星水果，一炸一大片'],['🌈','五颗连起来，会变出彩虹球，跟谁换就收光谁'],['🧊','在冰上面收水果，冰就化了；箱子要在旁边收'],['🐝','剩下一两个收不到，小蜜蜂会来帮忙']],
 inf:'没有步数，也没有目标，想收多久就收多久。',wild:'一共 40 步，天上一直掉有本事的水果，看能收几颗。',u:'颗'}"""
FRUT="""fruit:{hi:['嗨，我是 <b>Gary</b>！老奶奶的果园大丰收，水果多到收不完。','把<b>三颗一样的</b>排在一起就能收下。<b>不赶时间</b>，我教你！'],home:[['#go','按这里就继续玩。'],['#bit','这里有<b>道具</b>，过关会送，也可以用橘子买。'],['#bday','每天来领一篮水果。'],MDT,GMT]}"""
TOPT="""top:{hi:['嗨，我是 <b>Gary</b>！我捡到一颗旧陀螺，结果整条街的人都来找我比。','你来<b>发射</b>、<b>推陀螺</b>，我在旁边喊加油。先跟 Dave 练一场！'],home:[['#go','按这里就开打。先拿 3 分的赢。'],['#tc','这是你的<b>陀螺</b>。按左右换一颗看看，橘子可以升级。'],['#bday','<b>每天来领橘子</b>，连续七天越领越多。'],LVT,MDT,GMT]}"""
# 共用文件
p=f'{OUT}/gary/how.js';s=R(p);
# 等级页只讲等级；任务、成就、称号都有自己的页面了
import re as _r
i=s.index("function lvUI(){");j=s.index("\n",i)
s=s[:i]+"""function lvUI(){const L=lvOf(all().x),T_=ttl(L.l),N=TT.find(t=>t[0]>L.l);show(`<button class="x" aria-label="关掉">✕</button><h2>我的等级</h2><div class="lvh"><b>${L.l}</b><div><strong>${T_[1]} ${T_[2]}</strong><u><i style="width:${L.x/L.n*100}%"></i></u><small>${L.x} / ${L.n}</small></div></div><ul style="margin-top:14px"><li><i>🎁</i><span>升到 ${L.l+1} 级，送 ${pay(L.l+1)} 🍊</span></li>${N?`<li><i>👑</i><span>到 ${N[0]} 级，拿新称号「${N[2]}」</span></li>`:''}</ul>`,()=>{})}"""+s[j:]
s,_n=_r.subn(r"const TK=\[\['n'.*?\]\],tkV","const TK=[],tkV",s,1);assert _n==1
s=s.replace('goal:\'撑到天亮','goal:\'一路闯三个地方，撑到天亮',1).replace('撑到天亮就赢。','一路闯到天亮就赢。',1)
s=rp(s,"'gidle1','gchess1'],need=","'gidle1','gchess1','ggate1','gtop1','gsea1','gfruit1','gparty1'],need=")
s=rp(s,'function xp(n,md,rn=1){if(!CX||!(n>0))return;','function xp(n,md,rn=1){if(!CX||!(n>0))return;n=APP.xp(n,rn);')
s=rp(s,"if(CX.snd)CX.snd()}CX.save();chip()}","if(CX.snd)CX.snd()}CX.save();chip();for(const h of APP.up(b.l,L.l))xSay(h,0,3600)}")
s=rp(s,"window.HOW={R,open,modes,","window.HOW={TT,pay,R,open,modes,bind(c){CX=c},info(){const L=lvOf(all().x);return{l:L.l,x:L.x,n:L.n,t:ttl(L.l)[2]}},need(l){let n=0;for(let i=1;i<l;i++)n+=need(i);return Math.max(0,n-all().x)},")
s=rp(s,"GMT=['nav.gms','这些是我其他的游戏，点了就能去。']","GMT=['.aHome','点这里回<b>街上</b>。每个游戏都有自己的故事！']")
n0=len(s);s=re.sub(r"(\nrun:\{hi:\[.*?\],home:)\[.*?GMT\]\}",r"\1[['.aHome','跑得不错！点这里回<b>街上</b>，还有很多地方可以玩。']]}",s,count=1);assert len(s)<n0
s=rp(s,"阵容都可以。',wild:'每个角色一买就是 ★★，大招狂放，一开始就能上 9 个。',u:'场'}};","阵容都可以。',wild:'每个角色一买就是 ★★，大招狂放，一开始就能上 9 个。',u:'场'},\n"+TOPR+",\n"+SEAR+",\n"+FRUR+",\n"+PARR+"};")
s=rp(s,"GMT]}};","GMT]},\n"+TOPT+",\n"+SEAT+",\n"+PART+",\n"+FRUT+"};")
s=s.replace('HWT,GMT]','GMT]').replace('LVT,MDT','MDT').replace("MDT=['.hwr .m'","MDT=['.sub2 .m'")
s=s.replace('六个游戏','所有游戏')
CDR="""cards:{n:'三选一大乱斗',goal:'三张牌选一张，角色自己打。先打倒对面的大王就赢。',
 op:[['👆','三张牌，点一张','每 12 秒选一次，其他的不用管'],['🧢','光圈满了，点 Gary','他会丢一颗超级大橘子'],['🔄','点「换三张」','三张都不喜欢就换，一局有 2 次'],['🤖','点「自动选」','懒得选，就让 Gary 帮你选']],
 ru:[['⭐','选到一样的角色会升星，★★★ 又大又痛'],['💪','「强化」整局都有用，可以叠很多张'],['💥','「疯狂」马上发威：变巨人、橘子雨、大鹅冲锋'],['💫','倒下的人过几秒会自己回来'],['⏰','打到两分半进入决战，越打越痛']],
 inf:'大王一个接一个来，越来越强，看你能打倒几个。',wild:'大家一开场就是 ★★，每 6 秒选一次牌，疯狂牌特别多。',u:'个'},
chess:"""
s,n=re.subn(r"cards:\{n:'Gary 合成牌'.*?\nchess:",lambda m:CDR,s,count=1,flags=re.S);assert n==1
s,n=re.subn(r"\ncards:\{hi:.*?GMT\]\},",lambda m:"\ncards:{hi:['嗨，我是 <b>Gary</b>！Dave 摆了一张大牌桌，说赢了就把橘子全给我。','你只要<b>选牌</b>，打架交给我们。先来一场试试！'],home:[['#go','按这里就开打。'],['#bch','这里换<b>上场的角色</b>，橘子可以买新的，也可以升级。'],MDT,GMT]},",s,count=1,flags=re.S);assert n==1
s=rp(s,'if(!seen(g)&&c.fresh){calm(',"if(APP.first&&g==='run'){const t=setInterval(()=>{if((APP.hub().gf||{}).run){clearInterval(t);mark(g)}},700)}else if(APP.first&&c.fresh){calm(c.home,()=>{mark(g);mark(g+'_w');c.onTut()})}else if(!seen(g)&&c.fresh){calm(")
s=rp(s,'chip();intro(g,c);return e}','chip();APP.tidy();intro(g,c);return e}')
W(p,s)
p=f'{OUT}/gary/music.js';s=R(p)
s=rp(s,"SG.menu=","/* 陀螺大战：祭典大鼓加笛子，一路往前冲 */\nSG.top={g:-6.2,key:-3,b:[104,138,146],ld:['koto','whis','brass','koto','chip'],cp:['pizz','x..x..x...x..x..','x..x..x.x..x..x.'],bs:['bass','R...5...R...5...','R.RR..R.R.55..a.'],b2:'syn',ar:'harp',pd:'str',dr:{T:['x.....x.x.......','x..x..x.x..x.xxx'],K:['x.......x.......','x..x....x..x....'],s:['....x.......x...','....x..o....x.oo'],w:['x..x..x.........','..x...x...x..x..'],t:['x.o.x.o.x.o.x.o.']},\nA:sec('Am|Am|G|G|F|G|Am|Am',\"a a c' a e2 g2|a c' d' c' a4|b b d' b g2 d2|g a b d' b4|c' c' a f c'2 a2|d' d' b g d'2 b2|e' d' c' b a2 e2|a4 .4\"),B:sec('F|G|Em|Am|F|G|E7|E7',\"f'3 e' c'2 a2|g'3 f' d'2 b2|e'2 b2 g2 b2|c' b a e a4|f' e' c' a c'2 f'2|d' e' f' d' g'4|e'2 d' b g#2 b2|e'4 .4\"),C:sec('Dm|G|C|Am|Dm|G|E7|E7',\"d' f' d' a f2 a2|b d' b g d2 g2|e' g' e' c' g2 c'2|a c' e' c' a4|f'2 e' d' a4|g'2 f' d' b4|g#2 b2 d'2 e'2|g#'4 e'4\")};\nSG.menu=")
W(p,s)
p=f'{OUT}/gary/acct.js';s=R(p)
s=rp(s,'橘子，最高第 ${n(s.best)} 层`,triv:!(s.best>2)&&(s.bank||0)<=200&&(s.own||[]).length<4}','橘子，过了 ${n(s.bs||0)} 关`,triv:!(s.bs>0)&&!(s.best>2)&&(s.bank||0)<=200&&(s.own||[]).length<8}')
s=rp(s,"const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}}};","const ls=APP.raw;")
s=rp(s,"const KEYS=['g3save','gpsave','gstall1','gzombie1','gball1','gidle1','gchess1']","const KEYS=['gpsave','gstall1','gzombie1','gball1','gidle1','gchess1','ggate1','ahub','gtop1','gsea1','gfruit1','gparty1']")
s=rp(s,"async function up(k){","async function up(k){if(k!=='gtop1'&&k!=='gsea1'&&k!=='gfruit1'&&k!=='gparty1')return up0(k);try{await up0(k);delete FL[k]}catch(e){if(e.net)throw e;FL[k]=1}}\n/* 云端拒绝收的存档：记下来，老实告诉玩家，也绝不清掉手机上的 */const FL={},flN=()=>Object.keys(FL).map(k=>'「'+NM[k]+'」').join('');\nasync function up0(k){")
s=rp(s,"say(el?'存好了 ✓':'')","say(el?flN()?flN()+'云端还收不了，进度先留在这台手机。其他都存好了':'存好了 ✓':'')")
s=rp(s,"const set={};if(!A.bad)for(const k of KEYS)set[k]=null;","if(flN()&&!outS){outS=1;lock(0);return say(flN()+'还没存上云端。再点一次会退出，这份进度会留在这台手机')}const set={};if(!A.bad)for(const k of KEYS)if(!FL[k])set[k]=null;")
s=rp(s,"async function out(){","let outS=0;async function out(){")
s=rp(s,"await path('/'+k)","await path('/a_'+k)");s=rp(s,"await path('/'+k+'/t')","await path('/a_'+k+'/t')");s=rp(s,"'/save/'+A.uid+'/'+k+'.json","'/save/'+A.uid+'/a_'+k+'.json")
s=rp(s,"const l=pack(k),r=c[k];","const l=pack(k),r=c['a_'+k];")
s=rp(s,"const NM={g3save:'跑酷',","const NM={ahub:'钱包',ggate1:'守城',gtop1:'陀螺',gsea1:'大冒险',gfruit1:'消消乐',gparty1:'互坑大闯关',")
s=rp(s,"function info(k,d){const o=J(d)","function info(k,d){const r=info0(k,d);r.t=r.t.replace(/^0 橘子，?/,'')||'玩过';return r}\nfunction info0(k,d){const o=J(d)")
s=rp(s,"if(k==='gball1')return","if(k==='ahub')return{t:`${n(s.w)} 橘子`,triv:(s.w||0)<=600&&Object.keys(s.gf||{}).length<2};if(k==='ggate1')return{t:`第 ${(+s.lv||0)+1} 关`,triv:!(s.lv>1)};if(k==='gparty1')return{t:`比了 ${+s.n||0} 局`,triv:!(s.n>1)};if(k==='gfruit1')return{t:`过了 ${Math.max(0,(+s.lv||1)-1)} 关`,triv:!(s.lv>2)};if(k==='gtop1')return{t:`打赢 ${+s.best||0} 关`,triv:!(s.best>0)};if(k==='gsea1')return{t:`${+s.lv||1} 级，故事 ${+s.q||0}`,triv:!(s.q>0)};\n  if(k==='gball1')return")
s=rp(s,"else if(!g&&navigator.onLine!==false)open();","")
# 键盘弹出来以后画面会变矮：登录框改成从上面排，收起说明文字，横着拿时两格并排，正在打的那格一定看得到
s=rp(s,"s.textContent=`#ga{","s.textContent=`#ga.kb{align-items:start;padding:8px 16px}#ga.kb>div{padding:12px 16px 8px}#ga.kb h1{font-size:19px;margin:0 0 6px}#ga.kb form~*,#ga.kb h1+p{display:none}#ga.kb .gaM:empty{display:none}#ga.kb .gaM{margin:0 0 6px;min-height:0}@media(orientation:landscape) and (max-height:430px){#ga{grid-template-columns:minmax(0,620px)}#ga.kb h1{display:none}#ga form{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}#ga .gaM{min-height:0;margin:0 0 6px;grid-column:1/-1}#ga input,#ga .gaB{margin-bottom:6px;padding:11px 12px}}#ga{")
s=rp(s,"q('form').addEventListener('submit',","{const e0=el;for(const i of e0.querySelectorAll('input'))i.addEventListener('focus',()=>{if(e0.classList.contains('kb'))return;e0.classList.add('kb');requestAnimationFrame(()=>i.scrollIntoView({block:'nearest'}))});q('.gaN').addEventListener('input',e=>{const n=[...e.target.value].length;say(n>=10?'名字最多 10 个字':'')})}q('form').addEventListener('submit',")
s=rp(s,"if(nav){btn=","if(0){btn=")
s=rp(s,'<button class="gaL gaO">退出账号</button>','<button class="gaL gaO">退出账号</button><button class="gaL gaD">删除账号</button>')
s=rp(s,"q('.gaO').addEventListener('click',out);","q('.gaO').addEventListener('click',out);q('.gaD').addEventListener('click',wipe);")
s=rp(s,"/* 界面 */","""/* 删除账号：云端进度、排行榜纪录、登录资料全部删掉 */
let sure=0;async function wipe(){if(!sure){sure=1;q('.gaD').textContent='真的要删？再点一次';say('进度、橘子、排行榜纪录会全部删掉，找不回来');return}lock(1);busy=1;say('正在删除…');try{const t=await token();if(window.SOC)await SOC.wipe().catch(e=>{if(e.net)throw e});for(const n of['lb2','lb3','lb4','lb5','lb6','lb7','lb8','lb9','lb10','lb11'])await req(DB+'/'+n+'/'+A.uid+'.json?auth='+encodeURIComponent(t),{method:'DELETE'}).catch(e=>{if(!/^lb(8|1.)$/.test(n)||e.net)throw e});await req(DB+'/save/'+A.uid+'.json?auth='+encodeURIComponent(t),{method:'DELETE'});await req('https://identitytoolkit.googleapis.com/v1/accounts:delete?key='+KEY,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({idToken:t})});const set={};for(const k of KEYS)set[k]=null;ls.set('gaccP',JSON.stringify({set,acc:null}));location.href=location.pathname.replace(/gary[^/]*\\/$/,'')}catch(e){sure=0;busy=null;lock(0);say(e.net?'连不上网络，等一下再试':'没删成功，退出后重新登录再试一次')}}
/* 界面 */""")
s=s.replace('六个游戏通用','所有游戏通用').replace('六个游戏共用一个号','所有游戏共用一个号').replace('../gary-privacy.html','https://ttt0526.github.io/workbench-info/gary-privacy.html')
import acctui;s=acctui.view(s,rp)
W(p,s)
# 橘子收紧：橘子是十个游戏通用的，太好赚就什么都不稀奇了。每局给的统一调低大约三成（小摊和跑酷是捡多少算多少，不动）
ECO={'gary-party/main.js':[("const PT=[5,3,2,1],PAY=[70,45,30,20];","const PT=[5,3,2,1],PAY=[50,32,22,15];"),("o=PAY[pl]+Math.round(ME.or*1.2)","o=PAY[pl]+Math.round(ME.or*.8)"),("[420,260,160,110][pl]","[300,180,110,80][pl]")],
 'gary-top/rules.js':[("Math.round((70+n*9)*","Math.round((50+n*6.5)*")],
 'gary-zombie/index.html':[("(25+night*8)))*2.2);S.bank+=g","(25+night*8)))*1.6);S.bank+=g"),("const g=Math.round((coins+kills*.2)*2);S.bank+=g","const g=Math.round((coins+kills*.2)*1.5);S.bank+=g"),("t:'+'+(150+night*30)+' 橘子',f(){S.bank+=150+night*30}","t:'+'+(100+night*20)+' 橘子',f(){S.bank+=100+night*20}"),("t:'+'+(300+night*50)+' 橘子',f(){S.bank+=300+night*50}","t:'+'+(200+night*35)+' 橘子',f(){S.bank+=200+night*35}"),("t:'+600 橘子',f(){S.bank+=600}","t:'+400 橘子',f(){S.bank+=400}")],
 'gary-ball/index.html':[("got=Math.round([260,200,160,135,115][p-1]+(sz<14?sz:14+(sz-14)*.22)*9+coins);","got=Math.round([180,140,110,95,80][p-1]+(sz<14?sz:14+(sz-14)*.22)*6.5+coins*.8);"),("const got=Math.round((base*2.4+coins*1.5)*","const got=Math.round((base*1.7+coins*1.1)*")],
 'gary-cards/game.js':[("const o=Math.round((m==='wild'?27:30)*k+2.5*k*(k+1)+12);","const o=Math.round((m==='wild'?19:21)*k+1.8*k*(k+1)+9);")],
 'gary-chess/index.html':[("o=Math.round(w*(m==='wild'?22:14)+n*6);","o=Math.round(w*(m==='wild'?16:10)+n*4);")],
 'gary-gate/index.html':[("return Math.round(b*(o.hard?1.6:1))};","return Math.round(b*(o.hard?1.6:1)*.72)};")],
 'gary/how.js':[("ru:[['🧱','太大的东西粘不动，会弹开，先去粘小的'],","ru:[['🧱','太大的东西粘不动，会弹开，先去粘小的'],['🍦','院子门口有车挡着。先在外面滚大，回来把车吃掉，院子里全是你的'],['👋','车子一颠一颠，就是吃得下了'],"),("ru:[['❤️','被僵尸碰到会扣血，扣完就输'],","ru:[['❤️','被僵尸碰到会扣血，扣完就输'],['🚂','僵尸开火车：绕个大弯再回头，一颗橘子穿一串'],['✨','武器升到 5 级，再配对的道具，就能进化'],"),("pay=l=>Math.min(400,40+l*10)*","pay=l=>Math.min(260,26+l*6)*"),
  # 自走棋多一堂站位课（不算成绩、不影响段位）
  ("chess:{n:'Gary 自走棋',","chess:{les:'同一场架，只挪一个人，看结果怎么变',n:'Gary 自走棋',"),
  ("${m('inf','♾️ 无限',r.inf)}","${r.les?`<button class=\"md les\" data-a=\"les\"><b>🎓 站位课</b><span>${r.les}</span><small>两分钟。不算成绩，不影响段位</small></button>`:''}${m('inf','♾️ 无限',r.inf)}"),
  (".md{display:block;",".md.les{background:linear-gradient(#5a8cf0,#3a5ad0)}.md{display:block;")],
 'gary/index.html':[("S.fes=TODAY;S.bank+=800","S.fes=TODAY;S.bank+=400"),("const r_=DVD()==='dc'?300:150;","const r_=DVD()==='dc'?200:100;"),("' · 奖 '+(DVD()==='dc'?300:150)+","' · 奖 '+(DVD()==='dc'?200:100)+"),("礼物：800 🍊 + 3 张抽奖券","礼物：400 🍊 + 3 张抽奖券")],
 'gary-fruit/main.js':[("o=(first?80:20)+Math.max(0,star-old)*30+Math.min(60,left*4)*(first?1:0);","o=(first?55:14)+Math.max(0,star-old)*20+Math.min(40,left*3)*(first?1:0);"),("S.dd=DAY();S.bank+=300","S.dd=DAY();S.bank+=150"),("<b>300 颗橘子<br>","<b>150 颗橘子<br>")]}
# 买到新角色、新外观：隆重亮相
ECO.setdefault('gary-zombie/index.html',[]).append(("S.bank-=c.c;S.own.push(c.k);S.ch=c.k;save();SFX.evo();","S.bank-=c.c;S.own.push(c.k);S.ch=c.k;save();SFX.evo();APP.reveal({n:c.n,t:'新角色',img:'../av/'+c.k+'.webp',r:c.c>6000?3:c.c>2500?2:1,d:c.d});"))
ECO.setdefault('gary-ball/index.html',[]).extend([("S.bank-=c.c;S.own.push(c.k);SFX.win1();toast('解锁 '+c.n+'！')}","S.bank-=c.c;S.own.push(c.k);SFX.win1();APP.reveal({n:c.n,t:'新角色',e:c.e,r:c.r,d:c.si+' '+c.s+'：'+c.d})}"),("S.bank-=a.c;S.bo.push(a.k);SFX.win1()}","S.bank-=a.c;S.bo.push(a.k);SFX.win1();APP.reveal({n:a.n,t:'新球皮',e:'⚽',r:a.r})}"),("S.bank-=c.c;S.own.push(c.k);S.ch=c.k;save();SFX.win1();puff(0,1.4,1,40,0xffd04a,5,6);","S.bank-=c.c;S.own.push(c.k);S.ch=c.k;save();SFX.win1();puff(0,1.4,1,40,0xffd04a,5,6);APP.reveal({n:c.n,t:'新角色',e:c.e,r:c.r,d:c.si+' '+c.s+'：'+c.d});")])
ECO.setdefault('gary-stall/index.html',[]).append(("S.bank-=p;S.so.push(i);SFX.cash()}","S.bank-=p;S.so.push(i);SFX.cash();APP.reveal({n:SKN[i][0]+'摊子',t:'新摊子',e:'🏪',r:p>3000?3:p>1200?2:1})}"))
ECO.setdefault('gary-party/main.js',[]).append(("S.bank-=p;S.own.push(k);S.ch=k;save();SX.gold();conf(0,3,0);","S.bank-=p;S.own.push(k);S.ch=k;save();SX.gold();conf(0,3,0);APP.reveal({n:WHO[k].n,t:'新角色',img:'../av/'+k+'.webp',r:p>2000?3:p>1200?2:1,d:WHO[k].d});"))
# 滚大球：传说以上的角色先盖起来，买到才揭晓
ECO['gary-ball/index.html'].extend([("const o=S.own.includes(c.k),u=S.ch===c.k&&o;return`<div class=\"${u?'on':''} ${c.r>2?'sh':''}\" style=\"--c:${RC[c.r]}\"><em>${RAR[c.r]}</em><span class=\"pic\" data-p=\"${c.k}\">${c.e}</span><b>${c.n}</b><small><b>${c.si} ${c.s}</b><br>${c.d}${c.b?'<br><i>'+bnT(c.b,'　')+'</i>':''}</small>","const o=S.own.includes(c.k),u=S.ch===c.k&&o,my=c.r>2&&!o;return`<div class=\"${u?'on':''} ${c.r>2?'sh':''}${my?' mys':''}\" style=\"--c:${RC[c.r]}\"><em>${RAR[c.r]}</em><span class=\"pic\" ${my?'':`data-p=\"${c.k}\"`}>${my?'?':c.e}</span><b>${my?'？？？':c.n}</b><small>${my?`神秘的${RAR[c.r]}角色<br>买下来才揭晓`:`<b>${c.si} ${c.s}</b><br>${c.d}${c.b?'<br><i>'+bnT(c.b,'　')+'</i>':''}`}</small>"),("</style>",".bgr .mys .pic{background:radial-gradient(circle,#3a2a5a,#14101e)!important;color:#fff;font-weight:900;text-shadow:0 0 14px var(--c)}</style>")])
# 跑酷：买到衣服、帽子、角色、场景，隆重亮相
ECO.setdefault('gary/index.html',[]).append(("wear();card();beep(880,.12,'triangle',.07);toast('买好了：'+q.name)});","wear();card();beep(880,.12,'triangle',.07);{const L_={hat:typeof HATS!=='undefined'?HATS:[],out:typeof OUT!=='undefined'?OUT:[],ch:typeof CHARS!=='undefined'?CHARS:[]}[q.kind]||[],o_=L_[q.id]||L_.find&&L_.find(x=>x.k===q.id)||{};APP.reveal({n:q.name,t:{hat:'新帽子',out:'新套装',ch:'新角色',sc:'新场景'}[q.kind]||'新东西',e:o_.e||{hat:'🎩',out:'👕',ch:'🏃',sc:'🏞️'}[q.kind]||'🎁',r:o_.r??(q.price>6000?3:q.price>2500?2:1)})}});"))
for _f,_L in ECO.items():
    _t=R(f'{OUT}/{_f}')
    for _a,_b in _L:
        assert _t.count(_a)==1,(_f,_t.count(_a),_a[:50]);_t=_t.replace(_a,_b)
    W(f'{OUT}/{_f}',_t)
# 音乐：App 里一进游戏就响，网页上浏览器准的话也一样
mc=0
for d,_,fs in os.walk(OUT):
    for f in fs:
        if not f.endswith(('.html','.js')):continue
        q=os.path.join(d,f);t=R(q);k="addEventListener('pointerdown',()=>{if(!mOn)musicOn()},true)"
        if k in t:W(q,t.replace(k,k+";APP.snd(()=>{if(!mOn)musicOn()})"));mc+=1
assert mc==8,mc
# 离线：先存首页和第一个游戏，其他的在背景慢慢存
F=[]
for d,_,fs in os.walk(OUT):
    for f in fs:F.append(os.path.relpath(os.path.join(d,f),OUT).replace(os.sep,'/'))
F.sort();core=[f for f in F if '/' not in f or f.startswith('ui/') or f.startswith('av/') or f.startswith('gary/') and f not in('gary/xiaoliu.glb','gary/ballball.glb')]
s=R('app-src/sw.js').replace('__V__',str(VER)).replace('__CORE__',json.dumps(['./']+[f for f in core if f!='sw.js'])).replace('__REST__',json.dumps([f for f in F if f not in core]+[g+'/' for g in GS+['gary-top','gary-cards','gary-sea','gary-fruit','gary-party']]))
W(f'{OUT}/sw.js',s)
print('ok',len(F),'个文件')
