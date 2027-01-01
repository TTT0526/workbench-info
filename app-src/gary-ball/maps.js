/* ---------- 十张地图：每张的规则、长大的方式都不一样 ----------
   只有资料，不碰画面。S0 最小 → S1 → S2 → N 人和动物 → X/V 车 → T 树 → LP 路灯 → H 房子 → BT 大的 → G 大楼 → L 地标 → U 山、岛、飞船
   rule：stick 连粘 | hole 黑洞 | ride 会动的设施 | snow 雪球 | tide 潮水 | hop 弹跳 | step 爬高 | storm 沙尘暴 | color 吃对颜色 | herd 会跑的 */
const Q=s=>s.split(' ');
export const MAPS=[
{k:'town',o:0,n:'橘子小镇',e:'🏡',rule:'stick',rn:'连着粘，别停！',s:'碰到比你小的都会粘上来，连粘越多，吸得越远',hz:'hz_tom',zn:'橘子汁',zs:'橘子汁淹上来了，往中间滚！',c:'#f08a1a',
 g:0x93c86c,g2:0x82ba5e,rd:0x8f8b88,sd:0xe2d8c6,sky:0xa8daf6,su:0xfff0d6,si:2.6,hi:1.75,zc:[0xff9a1e,0xffc04a],gs:'road',
 S0:'orange apple lemon can flower grass bread duck orange flower pizza0 cooki',S1:'crate cone chick cat melon ball hydr bin pot gnome dog tvs guit teddy',S2:'bench mail bush bike sign table couch scoot',N:'man1 man2 man3 goose dog cow',X:'stall swing car',V:'car car van fire scoot',T:'tree tree2 tree',LP:'lamp',H:'house1 house2 house3 shop1 shop2',BT:'big bus',G:'tow1 tow2',L:'tv stad blimp',U:'mount blimp stad',
 lay:'home home home home park park market lot city city ring swirl plaza land land giant giant giant'},
{k:'city',o:3,n:'大城市',e:'🕳️',rule:'hole',rn:'你是地上的一个洞！',rb:'你是地上的<wbr>一个洞！',s:'比洞小的都会掉进来，洞越吃越大，最后整栋楼都掉下去',hz:'hz_soda',zn:'水泥',zs:'修路队来补马路了，往中间躲！',c:'#5a6ad8',
 g:0xa9cf8c,g2:0x98c07c,rd:0x74768a,sd:0xd8d4cc,sky:0xb8d4f0,su:0xffeccf,si:2.5,hi:1.7,zc:[0xb8b4ac,0xd8d4c8],gs:'road',
 S0:'can cup bread book shoe bottle bulb cooki orange can',S1:'cone bin hydr crate cat dog ball tvs guit noodl lant gift',S2:'bench mail scoot bike sign table drumB couch',N:'man1 man2 man3 man1 dog',X:'car stall tent car',V:'car car van bus scoot fire',T:'tree tree',LP:'lamp',H:'shop1 shop2 food house2',BT:'bus tow1 big',G:'tow1 tow2 tow3 tow2',L:'skyT tv stad skyT',U:'skyT stad blimp skyT',
 lay:'city city city city city city lot lot market market home park plaza ring land land giant giant giant'},
{k:'snow',km:0.85,o:2,n:'雪人镇',e:'⛄',rule:'snow',rn:'在雪地上滚就会变大！',rb:'在雪地上滚<wbr>就会变大！',s:'地很滑。撞到大东西会碎掉一块，碎的谁都能吃',hz:'hz_ice',zn:'雪水',zs:'雪融化了，往中间滚！',c:'#3f9ae0',
 gl:1.42,g:0xf4faff,g2:0xdcecfb,rd:0x9fc4e0,sd:0xffffff,sky:0xbfe0f6,su:0xfff0e0,si:2.3,hi:1.75,zc:[0x6ab8e8,0xb8e4fa],gs:'snow',fall:0xffffff,
 S0:'snowb apple bread cup book snowb candy marsh cooki',S1:'gift bird cat bin gnome cone gift skate teddy dog',S2:'snowm bench mail sign snowm stump cane',N:'ski man1 ski man3 deer deer',X:'snowc tent car bear',V:'car snowc van',T:'pine pine',LP:'lamp',H:'igl lodge lodge house2',BT:'bus igl lodge',G:'tow2 light',L:'castle snowK',U:'iceb mount castle',
 lay:'field field field field field home home home park park market ring swirl land land giant giant giant'},
{k:'fair',km:1.15,o:4,n:'游乐园',e:'🎡',rule:'ride',rn:'会动的都来了！',s:'弹簧床弹上天，转盘会甩人，大轮过来要躲开',hz:'hz_bal',zn:'彩色泡泡',zs:'泡泡淹上来了，往中间滚！',c:'#e8558a',
 g:0xa8d880,g2:0x98cc72,rd:0xffb0c4,sd:0xffeed6,sky:0xffd0dc,su:0xfff0d8,si:2.6,hi:1.75,zc:[0xff9ad0,0xffd8f0],gs:'lane',
 S0:'candy cup flower duck candy orange mint cooki marsh',S1:'ballo icec gift ball pump ballo cat teddy teddy donut lolli',S2:'pop table bench sign bush cann gumb',N:'clown man2 man3 goose ging',X:'swing stall tent tea elep',V:'van car van',T:'tree tree',LP:'lamp',H:'caro tents tents shop1',BT:'bus big caro',G:'ferris tow1',L:'ferris coast',U:'coast blimp stad',
 lay:'park park market market lot home ring ring ring swirl swirl plaza plaza land land giant giant giant'},
{k:'sea',km:1.15,o:8,n:'海底世界',e:'🐠',rule:'tide',rn:'涨潮漂起来，退潮抢珍珠！',s:'涨潮时谁也挡不住你，退潮会留下一堆大珍珠',hz:'hz_puf',zn:'墨汁',zs:'大章鱼喷墨汁了，往中间游！',c:'#1f9ac0',
 gl:1.3,g:0xe4ecc4,g2:0xb8dcc0,rd:0xcfe0b0,sd:0xf0e6bc,sky:0x3aa0cc,su:0xd0f4ff,si:2.1,hi:1.7,zc:[0x2a2350,0x5a4a90],gs:'sand',nr:1,fall:0xdff8ff,rise:1,
 S0:'pearl shell star weed crystal shell',S1:'fish fishB puffr clam seah crab',S2:'turt anch chest jelly weed',N:'diver octo fish fishB',X:'coral dolph coral',V:'subm dolph',T:'coral kelp coral',LP:'lampJ',H:'shelH domeH shelH',BT:'shark shark domeH',G:'wreck whale',L:'atl octoK',U:'corM atl whale',
 lay:'field field field park park ring ring ring swirl swirl home market plaza land land giant giant giant'},
{k:'space',km:1.15,o:11,n:'星际银河',e:'🌌',rule:'hop',rn:'这里很轻，弹着走！',s:'弹起来能跳过大东西，落地砸出一圈。「吐」会往后喷',hz:'hz_met',zn:'星云',zs:'紫色星云飘过来了，往中间弹！',c:'#7a4fe0',
 gl:1.12,g:0x7262bc,g2:0xa48ae6,rd:0x2c2360,sd:0xb49cf0,sky:0x140a30,su:0xe8dcff,si:2.4,hi:1.75,zc:[0xb040e0,0xff8ae0],gs:'crater',stars:1,nr:1,
 S0:'starY crystal comS batt rock starY',S1:'moonS alE helm moonS flag',S2:'mets satl robo laser',N:'alien astro alien robo',X:'plM plE rover dish',V:'spsh spsh rover',T:'crysP crys2 crysP',LP:'starL',H:'plA plB ufo caps',BT:'stat ufo plA',G:'satu jupi rocket',L:'sunL bhole ufoM',U:'cruis satu sunL jupi',
 lay:'field field field park park ring ring ring swirl swirl home market plaza land land giant giant giant'},
{k:'kit',km:1.45,o:9,n:'巨人厨房',e:'🍳',rule:'step',rn:'往高的桌面爬！',s:'洗碗水会涨上来，走斜坡上桌子。够大就直接翻上去',hz:'hz_pep',zn:'洗碗水',zs:'洗碗水涨上来了，快往上爬！',c:'#e0742a',
 gl:1.08,g:0xfaf0de,g2:0xe8d8c0,rd:0xd8a878,sd:0xe0c09a,sky:0xffe8c4,su:0xfff0d0,si:2.5,hi:1.75,zc:[0x58c8e8,0xd8f6ff],gs:'tile',tile:0xa8d4dc,nr:1,
 S0:'sugar choc grape chili candy cooki sugar',S1:'fegg toast sushi egg2 lemon donut pizza0',S2:'spoon fork mug onig',N:'mouse ant mouse ant',X:'milk sauce burg',V:'burg milk',T:'brocc peppr brocc',LP:'candl',H:'toasr potB ricec',BT:'pizzB pan potB',G:'fridg blend',L:'turk kett',U:'potT turk cakeT',
 lay:'field field park park market market ring ring swirl home home plaza lot land land giant giant giant'},
{k:'desert',km:1.1,o:10,n:'黄金沙漠',e:'🐪',rule:'storm',rn:'沙尘暴要来了！',s:'风会把小的吹跑，大的站得住。风里飞着好多金币，快抢',hz:'hz_cac',zn:'流沙',zs:'流沙围过来了，往中间滚！',c:'#d8902a',
 gl:1.16,g:0xf4d592,g2:0xe8c47c,rd:0xd0a464,sd:0xf6dca0,sky:0xffc88a,su:0xffe0a8,si:2.7,hi:1.6,zc:[0xb87a3a,0xe0b070],gs:'dune',nr:1,
 S0:'coin date scar rock bottle coin',S1:'vase lampG cacS scorp vase',S2:'cact cobra chest rug',N:'mummy merch mummy scorp',X:'camel jeep tent',V:'camel jeep',T:'cactT palm cactT',LP:'torch',H:'mudH mudH2 oasis',BT:'obel oasis mudH2',G:'pyrS phar',L:'pyr sphx',U:'dunM pyr sphx',
 lay:'field field field field park park ring ring swirl home home market plaza land land giant giant giant'},
{k:'candy',o:7,n:'糖果王国',e:'🍭',rule:'color',rn:'吃对颜色，长三倍！',s:'看上面写什么颜色，就专门吃那个颜色',hz:'hz_can',zn:'巧克力酱',zs:'巧克力酱淹上来了，往中间滚！',c:'#e85aa0',
 gl:1.14,g:0xffdce8,g2:0xffcadc,rd:0xb87a50,sd:0xfff0d8,sky:0xc8ecff,su:0xfff0e0,si:2.5,hi:1.75,zc:[0x6a3a22,0x9a5a34],gs:'road',nr:1,
 S0:'candy mint cooki marsh straw choc',S1:'donut cupc lolli pudd icec donut',S2:'cane macar gumb cane',N:'ging ging clown',X:'cakeS candyc lolliT',V:'candyc candyc van',T:'lolliT cottT cottT',LP:'caneL',H:'gingH cakeH donH',BT:'pizzB cakeH donH',G:'cakeT sund',L:'candK sund',U:'hillF icecM candK',
 lay:'home home park park park market market ring swirl swirl plaza lot land land giant giant giant'},
{k:'dino',km:1.45,o:6,n:'恐龙谷',e:'🦖',rule:'herd',rn:'吃的会跑，恐龙会追！',s:'追着吃。大霸王龙会咬你一口，等你够大就换你吃他',hz:'hz_egg',zn:'岩浆果酱',zs:'火山喷果酱了，往中间滚！',c:'#5a9a2a',
 gl:1.16,g:0xb8d67a,g2:0x9cc460,rd:0xb08a62,sd:0xcfb588,sky:0xffd9a8,su:0xffe2b0,si:2.6,hi:1.65,zc:[0xf0481a,0xffb02a],gs:'dune',nr:1,
 S0:'egg bone amber rock grass egg flower',S1:'nest mushr dinoB dinoB skul dinoB',S2:'fernB stump skul fernB goose',N:'cave dinoB rapt cave',X:'trike rapt fernT',V:'rapt trike rapt',T:'fernT palm fernT',LP:'torch',H:'caveH caveH rib',BT:'bront bront big',G:'trex bront mesa',L:'volc mesa',U:'volc mesa mount',
 lay:'field field field park park park ring ring swirl home home market plaza land land giant giant giant'}];
const F=['S0','S1','S2','N','X','V','T','LP','H','BT','G','L','U','lay'];for(const m of MAPS)for(const k of F)m[k]=Q(m[k]);
export const mapOf=k=>MAPS.find(m=>m.k===k)||MAPS[0];
/* 四种糖的颜色 */
export const COL4=[['粉色','#ff5a9a',0xff7ab0],['黄色','#ffc21e',0xffd84a],['蓝色','#3aa8f0',0x6ac8ff],['绿色','#4ab84a',0x8ae06a]];
/* 滚到多大能吃什么（kind=叫法）：从小到大七样，再加一样特大号的、一样占四格的 */
export const TR={town:'crate man1 car tree house1 tow1 tv tow1=超大楼 mount=超大山',city:'cone man1 tree car bus tow1 skyT tow1=超大楼 stad=超大球场',snow:'gift ski car pine igl snowK tow2 tow2=超大楼 iceb=超大冰山',fair:'teddy clown tree van caro ferris coast tow1=超大楼 coast=超大飞车',sea:'clam diver coral subm shelH wreck atl wreck=超大沉船 corM=超大珊瑚',space:'moonS alien crysP spsh plB plA sunL satu=超大土星 cruis=超大飞船',kit:'fegg mouse burg toasr pan fridg turk=大烤鸡 fridg=超大冰箱 potT=超大碗塔',desert:'vase mummy camel cactT=大仙人掌 mudH pyrS pyr phar=超大法老 dunM=超大沙山',candy:'donut ging candyc cottT gingH sund=大圣代 candK cakeT=超大蛋糕 hillF=超大雪山',dino:'nest cave rapt fernT caveH trex volc trex=巨型暴龙 volc=超大火山'};
