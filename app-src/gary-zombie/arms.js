/* ---------- 武器库：36 种，每一种的打法都不一样 ----------
   n 名字 e 图示 r 最少要多稀有才会掉 t 打法 d 说明 s 一句「怎么用最爽」
   dm 一下多痛 cd 隔几秒 v 飞多快 l 飞多久 R 多大 c 一次几颗 sp 散开 p 穿几只 kb 推多远 rg 打多远 */
export const RN=['普通','稀有','史诗','传说','神话'],RC=['#9aa4b2','#2f8ff0','#a24ff0','#f59a1a','#f03a5a'],RM=[1,1.38,1.9,2.6,3.5];
export const WP={
orange:{n:'橘子手枪',e:'🍊',r:0,t:'gun',d:'一颗一颗射橘子，稳稳的',s:'站远一点，瞄准了慢慢打',dm:14,cd:.27,v:19,l:.72,R:.26,c:1,p:0,kb:3,rg:12},
pan:{n:'平底锅',e:'🍳',r:0,t:'melee',d:'往前面拍一大片，全部打飞',s:'等他们围上来再拍',dm:36,cd:.52,arc:2.3,rg:2.7,kb:10},
slip:{n:'奶奶的拖鞋',e:'🩴',r:0,t:'boom',d:'飞出去再飞回来，来回都会打到',s:'对着一整排丢，回来再打一次',dm:17,cd:.72,v:14,l:.95,R:.5,c:1,kb:5,rg:8},
tomato:{n:'番茄散弹枪',e:'🍅',r:0,t:'gun',d:'一次喷出六颗番茄，越近越痛',s:'贴到脸上再开',dm:12.5,cd:.78,v:17,l:.4,R:.26,c:6,sp:.58,p:0,kb:5,rg:6.5},
fish:{n:'鱼骨头连弩',e:'🐟',r:0,t:'gun',d:'一次连射三根鱼刺，会穿过去',s:'让他们排成一列再射',dm:12,cd:.62,v:22,l:.55,R:.2,c:1,bu:3,p:1,kb:1.5,rg:11},
banana:{n:'香蕉皮',e:'🍌',r:0,t:'trap',d:'丢在地上，踩到就滑飞，还会撞倒旁边的',s:'铺在门口，最多六块',dm:70,cd:.4,R:.65,c:1,mx:8,kb:19,rg:3},
popcorn:{n:'爆米花机',e:'🍿',r:0,t:'gun',d:'按越久转越快，爆米花喷不停',s:'一直按着别放手',dm:8,cd:.088,v:17,l:.62,R:.2,c:1,sp:.34,p:0,kb:1.6,rg:9.5,spin:1},
bread:{n:'长棍面包狙击枪',e:'🥖',r:1,t:'gun',d:'一条面包射穿一整排，打得超级远',s:'找一条直线，一发串到底',dm:62,cd:1.02,v:40,l:.5,R:.32,c:1,p:99,kb:7,rg:17},
yarn:{n:'毛线球',e:'🧶',r:1,t:'orbit',d:'绕着你转，按住会转得更开',s:'直接走进僵尸堆里',dm:22,cd:.35,R:.55,mx:3,kb:6,rg:3},
melon:{n:'西瓜手雷',e:'🍉',r:1,t:'lob',d:'丢出去炸开一大片西瓜子',s:'丢在最挤的地方',dm:36,cd:1,R:2.1,c:1,kb:9,rg:9},
goose:{n:'大鹅',e:'🦢',r:1,t:'pet',d:'放出去自己追着咬，最多三只',s:'放完就换另一把武器继续打',dm:15,cd:.7,l:13,v:8.5,c:1,mx:3,kb:5,rg:10},
ice:{n:'冰棒喷枪',e:'🧊',r:1,t:'cone',d:'喷冷气，喷久了直接冻成冰块',s:'先冻住，再换大武器敲碎',dm:4,cd:.12,arc:.75,rg:5.2,fz:1,kb:0},
bulb:{n:'漏电灯泡',e:'💡',r:1,t:'chain',d:'电一只，还会跳到旁边的身上',s:'越挤越好用',dm:19,cd:.6,c:4,j:3.8,rg:8.5,kb:1},
bubble:{n:'泡泡枪',e:'🫧',r:1,t:'gun',d:'把僵尸包进泡泡飘起来，破掉再痛一次',s:'先包住跑最快的',dm:22,cd:.46,v:8,l:1.5,R:.5,c:1,p:0,kb:0,wrap:1,rg:9},
pong:{n:'乒乓球拍',e:'🏓',r:1,t:'gun',d:'球会在墙壁和僵尸之间弹来弹去',s:'对着走廊和墙角打',dm:9,cd:.34,v:18,l:1.7,R:.22,c:1,p:0,bn:4,bw:1,kb:2,rg:13},
soap:{n:'洗洁精',e:'🧴',r:1,t:'pool',d:'喷一滩泡泡水，僵尸踩到就滑倒撞在一起',s:'喷在他们一定会走的路上',dm:12,cd:.8,R:1.75,l:7,c:1,slide:1,rg:6.5,kb:0},
chili:{n:'辣椒喷火枪',e:'🌶️',r:2,t:'cone',d:'喷出一条火，烧到的会一直痛',s:'边退边喷，全部跟着烧起来',dm:3.4,cd:.1,arc:.62,rg:5,burn:1,kb:.4},
horn:{n:'大喇叭',e:'📢',r:2,t:'wave',d:'大喊一声，整排吹飞撞墙',s:'往墙壁和大坑的方向吹',dm:22,cd:.82,arc:1.35,rg:6.4,kb:19,stun:.4},
bee:{n:'蜂窝',e:'🐝',r:2,t:'gun',d:'一摇就飞出一群蜜蜂，自己找人叮',s:'不用瞄准，躲在后面放',dm:7,cd:.62,v:10,l:3.2,R:.3,c:3,sp:1.6,p:3,hm:7,kb:1,rg:12},
bowl:{n:'保龄球',e:'🎳',r:2,t:'gun',d:'一路滚过去全部撞倒，撞墙会弹回来',s:'一次撞五只以上就是全倒',dm:34,cd:1.15,v:13,l:2,R:.62,c:1,p:99,bw:1,kb:13,rg:12,strike:1},
torch:{n:'超亮手电筒',e:'🔦',r:2,t:'beam',d:'一道光照过去，整条线都在烧',s:'慢慢扫，不要乱晃',dm:4.2,cd:.1,rg:9.5,w:.55,kb:.7},
fan:{n:'电风扇',e:'🌪️',r:2,t:'vort',d:'吹出一个小龙卷风，把僵尸全部卷进去',s:'卷成一团，再丢一颗大的',dm:4.8,cd:1.4,v:5,l:3.1,R:1.9,c:1,rg:9,kb:0},
rod:{n:'钓鱼竿',e:'🎣',r:2,t:'hook',d:'钩住一只，甩过来砸进僵尸堆',s:'钩后面最胖的，砸前面一群',dm:25,cd:.85,R:2,rg:11,kb:8},
boba:{n:'珍珠奶茶枪',e:'🧋',r:2,t:'gun',d:'珍珠黏在身上越来越慢，黏满五颗就爆开',s:'盯着一只打到爆',dm:9.5,cd:.17,v:18,l:.65,R:.22,c:1,p:0,stk:1,kb:.6,rg:10.5},
cactus:{n:'仙人掌盆栽',e:'🌵',r:2,t:'sentry',d:'种在地上，自己往四面八方射刺',s:'种在基地旁边，最多三盆',dm:18,cd:.9,l:18,mx:3,c:1,rg:5.5,kb:2},
plane:{n:'纸飞机',e:'✈️',r:2,t:'gun',d:'一次飞出两架，自己转弯追人再炸开',s:'躲在墙后面也打得到',dm:19,cd:.7,v:12,l:2,R:.25,c:2,sp:1.1,p:0,hm:5,ex:1.35,kb:5,rg:13},
drum:{n:'大鼓',e:'🥁',r:2,t:'beat',d:'敲一下一圈声波，第四下最大声',s:'跟着节奏一直敲',dm:17,cd:.42,R:3.3,kb:6,rg:3.6},
cannon:{n:'西瓜大炮',e:'🍈',r:3,t:'charge',d:'按住越久西瓜越大，放手轰出去',s:'集满再放，一发清场',dm:50,cd:.5,ct:1.25,R:3.6,kb:15,rg:12},
cart:{n:'购物车大队',e:'🛒',r:3,t:'cart',d:'叫来三台购物车，一路冲过去',s:'站在门口对着外面放',dm:24,cd:1.25,v:17,l:1.25,R:.95,c:3,kb:14,rg:14},
mic:{n:'KTV 麦克风',e:'🎤',r:3,t:'sing',d:'一开口，旁边的僵尸全部停下来跳舞',s:'站在基地前面一直唱',dm:15,cd:.5,R:4.5,kb:0,rg:4.5},
robo:{n:'扫地机器人',e:'🤖',r:3,t:'pet',d:'自己跑出去把小僵尸吸进肚子，满了喷出来',s:'放两台就不用管了',dm:20,cd:1,l:16,v:5.6,c:1,mx:2,kb:3,rg:10,vac:1},
durian:{n:'榴莲流星',e:'⭐',r:3,t:'lob',d:'砸下去，然后原地打转射出一圈一圈的刺',s:'砸在大王脚边',dm:28,cd:1.1,R:1.7,c:1,kb:7,rg:9,thorn:3},
brella:{n:'旋转雨伞',e:'☂️',r:3,t:'shield',d:'撑着往前顶，前面的口水和攻击全部挡掉',s:'顶着冲进去',dm:17,cd:.14,arc:2.2,rg:2.6,kb:6},
gat:{n:'橘子加特林',e:'🍊',r:3,t:'gun',d:'一秒十五颗橘子，打得停不下来',s:'先转热，再扫一整圈',dm:5.6,cd:.066,v:21,l:.68,R:.24,c:1,sp:.2,p:1,kb:1.4,rg:12,spin:1},
noodle:{n:'拉面长鞭',e:'🍜',r:4,t:'melee',d:'甩出一条超长拉面，扫一大圈还会烫',s:'站在中间甩，谁都靠不过来',dm:21,cd:.5,arc:2.7,rg:5.2,kb:8,burn:1},
hammer:{n:'月亮大锤',e:'🔨',r:4,t:'slam',d:'一锤下去，地面整圈翻起来',s:'跳进最挤的地方敲',dm:110,cd:.62,R:3.2,rg:1.6,kb:14,stun:.9},
hotpot:{n:'麻辣火锅',e:'🍲',r:4,t:'pool',d:'泼出一锅滚汤，走进来的全部烫熟',s:'泼在路口，再吹他们进去',dm:4.5,cd:1.05,R:2.4,l:5,c:1,rg:8,kb:0,hot:1}};
export const WK=Object.keys(WP);
/* ---------- 配件：可以一直叠，越叠越夸张 ---------- */
export const MD={
prc:{n:'串烧签',e:'🍢',d:'多穿过 1 只（不会飞的武器：打得更远）',mx:6},bnc:{n:'弹力球',e:'🏀',d:'打中会弹到下一只（不会飞的武器：弹出小橘子）',mx:6},
crit:{n:'幸运草',e:'🍀',d:'12% 机会打出双倍伤害',mx:6},vamp:{n:'吸管',e:'🥤',d:'打倒僵尸会回一点血',mx:5},
frz:{n:'冰块',e:'🧊',d:'打中有机会把他冻住',mx:4},brn:{n:'打火机',e:'🔥',d:'打中会烧起来',mx:5},
exp:{n:'鞭炮',e:'🧨',d:'打倒的僵尸有机会爆开',mx:5},spl:{n:'剥橘子',e:'🍊',d:'打倒时飞出几瓣小橘子',mx:4},
big:{n:'放大镜',e:'🔍',d:'武器变大两成，再痛一点',mx:5},rap:{n:'快手手套',e:'🧤',d:'打得快 14%',mx:7},
dbl:{n:'多一份',e:'➕',d:'每次多打 1 份',mx:4},zap:{n:'静电毛衣',e:'⚡',d:'打中有机会电到旁边两只',mx:5},
pow:{n:'蛋白粉',e:'🥛',d:'伤害多 15%',mx:9}};
export const MK=Object.keys(MD);
/* ---------- 神像：三选一。有的很赚，有的要付出代价（bad） ---------- */
export const BF={
 atk:{n:'大力神',e:'💪',d:'伤害 +20%'},hp:{n:'胖胖神',e:'❤️',d:'最多血量 +35，马上补满'},spd:{n:'飞毛腿神',e:'👟',d:'跑得快 14%'},rap:{n:'急急神',e:'⏩',d:'打得快 15%'},
 vamp:{n:'蚊子神',e:'❤️',d:'打倒僵尸会回血'},smell:{n:'臭袜子神',e:'🧦',d:'「装僵尸」满得快一半'},lead:{n:'广场舞神',e:'🕺',d:'装僵尸时，跟着你的僵尸撞得更痛，多撑 3 秒'},
 fix:{n:'水电工神',e:'🔧',d:'基地自己慢慢修好'},wall:{n:'围栏神',e:'🧱',d:'围栏多扛 60%'},tur:{n:'炮塔神',e:'🗼',d:'炮塔伤害 +60%'},luck:{n:'招财猫',e:'🐱',d:'硬币多三成，宝箱更好'},
 glass:{n:'玻璃心神',e:'💔',d:'伤害 +55%',bad:'最多血量少三成'},greed:{n:'贪心神',e:'🤑',d:'马上给你 160 硬币',bad:'下一波僵尸多三成'},giant:{n:'巨人神',e:'🐘',d:'你变大：伤害 +25%、血量 +60',bad:'跑得慢一点'},
 pawn:{n:'当铺神',e:'🏺',d:'手上的武器直接升一阶稀有度',bad:'基地扣两成血'},dice:{n:'骰子神',e:'🎲',d:'马上得到 2 个随机配件',bad:'血剩一半'}};
export const BK=Object.keys(BF);
/* ---------- 僵尸 ----------
   hp 血 v 速度 r 胖瘦 d 攻击 m 硬币 s 大小 tg 喜欢打谁：0 只打基地 1 只追人，中间是机会 lv 从多难开始出现 w 多常见 */
export const ZD={
walk:{n:'普通僵尸',src:'gary',hp:25,v:1.75,r:.45,d:8,m:2,s:1,tg:.38,lv:0,w:10,tip:'慢慢走过来，数量最多'},
cat:{n:'僵尸猫',src:'cat',hp:11,v:3.7,r:.36,d:5,m:1,s:.82,tg:.75,lv:.4,w:4,tip:'又小又快，成群结队'},
run:{n:'快跑僵尸',src:'dave',hp:20,v:3,r:.44,d:8,m:2,s:.95,tg:.65,lv:1,w:4,tip:'跑得快，先打他'},
lid:{n:'锅盖僵尸',src:'gary',hp:38,v:1.7,r:.48,d:10,m:4,s:1.04,tg:.3,lv:1.7,w:2.4,tip:'锅盖先挡一波伤害'},
fat:{n:'大块头奶奶',src:'granny',hp:115,v:1.25,r:.68,d:19,m:8,s:1.32,tg:0,lv:2,w:1.6,tip:'血很厚，专门拆基地'},
thief:{n:'小偷僵尸',src:'dave',hp:34,v:3.1,r:.44,d:5,m:9,s:.96,tg:0,lv:2.3,w:.7,tip:'偷了硬币就跑，追到他加倍还你'},
spit:{n:'口水僵尸',src:'gary',hp:27,v:1.7,r:.46,d:9,m:4,s:1,tg:.8,lv:2.6,w:1.8,tip:'站远远地吐口水，横着走就能躲'},
dash:{n:'橄榄球僵尸',src:'dave',hp:48,v:1.8,r:.5,d:15,m:6,s:1.08,tg:.7,lv:3.3,w:1.4,tip:'地上出现红线就会冲过来'},
dig:{n:'矿工僵尸',src:'gary',hp:42,v:2.3,r:.46,d:12,m:6,s:1,tg:0,lv:3.8,w:1.2,tip:'钻地下绕过围栏，看土堆从哪里来'},
split:{n:'果冻僵尸',src:'granny',hp:52,v:1.6,r:.58,d:11,m:4,s:1.16,tg:.3,lv:4.4,w:1.5,tip:'打倒会变成三只小的'},
boom:{n:'爆竹僵尸',src:'gary',hp:26,v:2.6,r:.5,d:22,m:5,s:1.02,tg:.25,lv:4.8,w:1.5,tip:'靠近就爆炸，在他旁边都是僵尸的时候打他'},
drum:{n:'鼓手僵尸',src:'dave',hp:58,v:1.5,r:.5,d:8,m:9,s:1.06,tg:0,lv:5.2,w:.8,tip:'他一敲鼓，旁边的全部跑得更快'},
heal:{n:'护士僵尸',src:'granny',hp:42,v:1.5,r:.46,d:7,m:8,s:.98,tg:.2,lv:5.8,w:.8,tip:'帮旁边的僵尸补血，先打他'},
mini:{n:'小果冻',src:'gary',hp:9,v:3,r:.3,d:5,m:1,s:.58,tg:.5,lv:99,w:0,tip:''},
boss:{n:'大王',src:'gary',hp:1500,v:1.7,r:1.25,d:18,m:90,s:2.5,tg:.5,lv:99,w:0,tip:''}};
export const ZKS=Object.keys(ZD);
/* ---------- 大王：每个区一个，招式不一样。mv 平常的招 u 生气以后多的招 f 射什么 sw 叫什么冲过来 cl 叫哪种小弟 ---------- */
export const BOS={
orch:{n:'果园大王 Gary',k:'gary',say:'「这里的橘子，全部是我的！」',c:[0xf07a1a,0x4a7a2a],mv:['stomp','rain','call'],u:'jump',f:'orange',cl:['walk','cat']},
scare:{n:'稻草人 Gary',k:'gary',say:'「我站了一整年，脚好酸！」',c:[0xc8963a,0x5a7ab0],mv:['spin','call','goo'],u:'spin',f:'orange',cl:['walk','run']},
ghost:{n:'幽灵奶奶',k:'granny',say:'「乖孙……奶奶在你后面……」',c:[0xb8a0f0,0x7a68c0],mv:['tele','ringb','call'],u:'tele3',f:'spit',g:0x5a3aff,cl:['walk','cat']},
pump:{n:'南瓜头 Dave',k:'dave',say:'「不给糖？那就给我脑袋！」',c:[0x4a2a6a,0x2a2a30],mv:['rain','spin','call'],u:'ring3',f:'pump',cl:['walk','run']},
coach:{n:'体育老师 Gary',k:'gary',say:'「操场跑一百圈！现在！」',c:[0xf0f4fa,0x2f6ae0],mv:['dash3','ringb','call'],u:'dash3',f:'bball',cl:['run','run']},
robo:{n:'机器奶奶',k:'granny',say:'「走廊不准跑，全部榨成汁！」',c:[0x8a98a8,0x4a5666],mv:['lane','beam','goo'],u:'beam',f:'can',sw:'barrel',cl:['walk','lid']},
chef:{n:'食堂大厨 Dave',k:'dave',say:'「不吃完的，就变成菜！」',c:[0xfafafa,0x3a3a44],mv:['rain','goo','stomp'],u:'rain',f:'tomato',cl:['fat','walk']},
head:{n:'校长 Dave',k:'dave',say:'「没写作业的，给我站住！」',c:[0x2a3a6a,0x3a3a44],mv:['rain','ringb','dash3'],u:'spiral',f:'chalk',cl:['walk','lid']},
taxi:{n:'暴走外卖 Dave',k:'dave',say:'「你的外卖到了，超级辣的！」',c:[0xffc21e,0x2a2a30],mv:['dash3','lane','goo'],u:'lane',f:'can',sw:'car',cl:['run','walk']},
taste:{n:'试吃大王 Gary',k:'gary',say:'「免费的，我全部都要！」',c:[0xff8ac0,0x7a4a2a],mv:['jump','rain','call'],u:'jump',f:'donut',cl:['cat','fat']},
ice:{n:'冰淇淋奶奶',k:'granny',say:'「外面热，进来冻一下嘛。」',c:[0xbfeaff,0xff9ac8],mv:['ringb','goo','call'],u:'ring3',f:'icec',g:0x2a8aff,cl:['walk','spit']},
sale:{n:'大促奶奶',k:'granny',say:'「买一送一！买你送命！」',c:[0xe5392e,0xffd23a],mv:['lane','rain','call'],u:'lane',f:'can',sw:'cart',cl:['walk','fat']},
surf:{n:'冲浪 Gary',k:'gary',say:'「浪来了！站好别哭！」',c:[0x3fc8e8,0xffc83a],mv:['wave','jump','goo'],u:'wave',f:'spit',sw:'wave',cl:['cat','walk']},
pirate:{n:'海盗 Dave',k:'dave',say:'「你的基地，现在是我的船！」',c:[0x8a2a2a,0x2a2430],mv:['rain','spin','call'],u:'rain',f:'cball',cl:['run','thief']},
duckk:{n:'小鸭鸭奶奶',k:'granny',say:'「呱！这里只准我游！」',c:[0xffd83a,0x3f9fd8],mv:['wave','ringb','stomp'],u:'ring3',f:'ball',sw:'wave',cl:['cat','split']},
lampy:{n:'守塔人 Gary',k:'gary',say:'「看我！看我！看着光！」',c:[0x2a4a7a,0xe8e0d0],mv:['beam','rain','call'],u:'beam',f:'cball',cl:['walk','dig']},
magic:{n:'魔术师 Dave',k:'dave',say:'「猜猜看，我在哪一边？」',c:[0x2a1a4a,0xe8384a],mv:['tele','spiral','goo'],u:'tele3',f:'card',cl:['cat','walk']},
knight:{n:'木马骑士 Gary',k:'gary',say:'「驾！本骑士永远不下马！」',c:[0xffc83a,0xf4f0ff],mv:['dash3','stomp','ringb'],u:'dash3',f:'ball',cl:['run','dash']},
ghost2:{n:'唱片骑师奶奶',k:'granny',say:'「放大一点！死人都要跳！」',c:[0xff4fd0,0x3a2a5a],mv:['ring3','call','spiral'],u:'spiral',f:'note',g:0xa020c0,cl:['drum','walk']},
train:{n:'列车长 Gary',k:'gary',say:'「末班车，直达地狱站！」',c:[0x1f3a7a,0x1f3a7a],mv:['lane','spiral','stomp'],u:'lane',f:'tick',sw:'train',cl:['walk','lid']},
clown:{n:'小丑 Gary',k:'gary',say:'「来玩嘛！票价是你的脑袋！」',c:[0xff4fa0,0x3f8fe8],mv:['spiral','rain','jump'],u:'ring3',f:'ball',cl:['split','boom']}};
/* ---------- 难度 ---------- */
export const DIF=[{k:0,n:'简单',s:'慢慢来，先玩懂',hp:.72,dm:.6,ct:.85,o:.85},{k:1,n:'普通',s:'刚刚好',hp:1,dm:1,ct:1,o:1},{k:2,n:'困难',s:'僵尸更硬更多',hp:1.45,dm:1.35,ct:1.15,o:1.25},{k:3,n:'噩梦',s:'你确定？',hp:2.1,dm:1.75,ct:1.3,o:1.5}];
/* ---------- 永久加强（橘子买）：一点点就好，主要还是靠局里捡 ---------- */
export const ATT=[{k:'atk',e:'⚔️',n:'力气',d:'伤害 +2%',v:.02,m:8,c:30},{k:'spd',e:'⏱️',n:'手速',d:'打得快 +1.5%',v:.015,m:6,c:35},{k:'hp',e:'❤️',n:'血量',d:'最多血量 +5',v:5,m:8,c:25},{k:'reg',e:'💚',n:'回血',d:'每秒多回 0.2',v:.2,m:5,c:35},{k:'arm',e:'🛡️',n:'皮厚',d:'受伤 -2%',v:.02,m:5,c:40},{k:'mv',e:'👟',n:'脚程',d:'跑得快 +1.5%',v:.015,m:5,c:30},{k:'crit',e:'💥',n:'运气',d:'暴击 +1%',v:.01,m:6,c:40},{k:'mag',e:'🧲',n:'磁力',d:'吸硬币远 +15%',v:.15,m:4,c:25},{k:'rev',e:'👼',n:'再站起来',d:'每一局第一次倒下，马上站起来',v:1,m:1,c:200}];
