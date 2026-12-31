/* ---------- 一整场：50 个人是谁、每一轮玩什么、最后第几名。全部用种子算，每台手机一样 ---------- */
import {rng,cl,MODES} from './rules.js';
export const CH=['gary','dave','granny','cat','penguin'];
const NM='打嗝的薯条 会飞的拖鞋 阿嬷的假牙 半夜吃泡面 别推我会哭 睡过头三次 隔壁老王的猫 橘子皮收藏家 冰箱里的光 迷路的外卖 一脚踩空 上课打瞌睡 洗碗机 忘记关火 三分钟热度 会叫的水壶 晒不干的袜子 丢三落四 爱吃香菜 不吃香菜 电梯里放屁 雨天没带伞 头发很翘 走路撞墙 大声公 小声公 土豆兄弟 今天也想躺 减肥明天开始 偷吃的手 左右不分 倒数第一 差一点点 作业被狗吃 打包带走 加辣不加葱 半糖去冰 猪脚饭 卤蛋侠 地瓜超人 泡泡糖黏头发 煎蛋破了 吐司边 剩菜大王 抢遥控器 喊妈来接我 穿反的衣服 鞋带没绑 打翻牛奶 蚊子叮脚底 睡觉流口水 天天迟到 排队排错 找不到眼镜 眼镜在头上 冷笑话 跑步喘 跳绳三下 掉进水沟 风吹假发 按错楼层 手机没电 只剩一格电 找零钱 路边摊老板 鸡排加大 珍珠吸不到 汤很烫 烫到舌头 咬到嘴巴 打喷嚏 憋不住了 转圈会晕 看热闹的 路过而已 被迫参加 来凑人数 我妈叫我来 第一次玩 随便按按 乱跑一通 别看我 不要丢我 救命啊啊 谁推我 我没有推 冤枉啊'.split(' ');
/* 便宜好笑的帽子：平底锅盖、橘子皮、汉堡面包…… */
export const BH=['','','straw','chef','cowboy','lid','peel','bun','cone','duck','pot'];
const C1=[0xe8402a,0x2f8cf0,0xffc02a,0x3fae4a,0xa04fe8,0xff7fb8,0x18b8b0,0xf07a1a,0x7ac83a,0x5a6ae8,0xd84a8a,0xf4f0e8,0x4a5060,0xb87a3a],C2=[0xffffff,0xffd23a,0x2f2a3a,0xe8402a,0x2f8cf0,0x3fae4a,0xf5a14a,0x8a5ad8];
export const TC=[0xff5a3a,0x2f9cff,0xffc21a,0x44c04a,0xb46aff,0xff7ac0,0x20c8c0,0xff9a3a,0x9ad83a,0x6a7af0,0xe85a9a,0xd8d0c0,0x7a8090,0xc88a4a,0x5ad0a0,0xf06a6a,0x88b0ff,0xe0d050,0x60b060,0xc080e0,0xff90a0,0x50a0b0,0xd0a070,0xa0a0f0,0xb0d090];
/* o={k 一队几人, sd 种子, hu:[{n,ch,hat,bk}], lv 电脑多强 0~1} */
export function roster(o){const k=o.k||1,N=Math.ceil(50/k)*k,R=rng(o.sd^0x9e37),nm=NM.slice(),L=[];for(let i=nm.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[nm[i],nm[j]]=[nm[j],nm[i]]}const hu=o.hu.length;
 for(let i=0;i<N;i++){const h=o.hu[i],tm=Math.floor(i/k),mate=k>1&&tm*k<hu,u=R();if(h)L.push({i,tm,hu:1,k:CH.includes(h.ch)?h.ch:'gary',nm:h.n,hat:h.hat||'',bk:h.bk||'',c1:0,c2:0,sk:.6});else{const lv=o.lv||0;let sk=mate?.6+u*.25:cl(Math.pow(u,1.25-lv*.6)*(.8+lv*.18)+lv*.12+.03,.03,.97);L.push({i,tm,hu:0,k:CH[Math.floor(R()*5)],nm:nm[i%nm.length],hat:BH[Math.floor(R()*BH.length)],bk:'',c1:C1[Math.floor(R()*C1.length)],c2:C2[Math.floor(R()*C2.length)],sk})}}return L}
/* 每一轮留几队 */
export const cuts=k=>({1:[32,18,8,1],2:[16,9,4,1],3:[11,6,3,1],4:[8,5,2,1]})[k]||[32,18,8,1];
export const ORDER=['boat','orange','goose','needle','menu','gate','sock','lid','drum','push','toast','king'];
/* 这一场的四轮：不重复；一定有一轮不是「活到最后」；新手第一场挑最好懂的 */
export function plan(o){const R=rng(o.sd^0x51f1),pick=(L,no)=>{const q=L.filter(m=>MODES[m]&&!no.includes(m));return q[Math.floor(R()*q.length)]};let seq;if(o.first)seq=['boat','orange','needle','king'];else{const got=['orange','gate','push'],gi=Math.floor(R()*3),pool=[['boat','goose','menu','needle','drum'],['boat','sock','goose','menu','needle','drum','lid'],['sock','lid','needle','goose','drum','boat','menu']],av=o.av||[];seq=[];for(let r=0;r<3;r++){const L=r===gi?got:pool[r].concat(R()<.18&&!seq.some(m=>got.includes(m))?got:[]);const f=L.filter(m=>!av.includes(m));seq.push(pick(f.length?f:L,seq)||pick(L,seq))}const F=['king','toast'].filter(m=>!av.includes(m));seq.push(pick(F.length?F:['king','toast'],seq))}
 if(o.only)seq=o.only;return seq.map((mode,r)=>({mode,vr:Math.floor(R()*MODES[mode].V.length),sd:(o.sd+r*7919+13)>>>0}))}
/* 大赛分：打得越后面越多，坑到人有一点点加成。只加不减 */
export const PTS=(rd,win,kos,place)=>[3,9,20,34][Math.min(3,rd)]+(win?46:0)+Math.min(10,kos)+(place<=3&&!win?8:0);
export const TIER=[[0,'纸杯','#b98a5a'],[60,'搪瓷碗','#5a9ad8'],[180,'平底锅','#7a828e'],[420,'铜锅','#c8743a'],[800,'银锅','#9ab0c4'],[1500,'金锅','#e8a81a'],[2800,'大鹅王','#e8386a']];
export const tier=p=>{let i=0;while(i<TIER.length-1&&p>=TIER[i+1][0])i++;const a=TIER[i],b=TIER[i+1];return{i,n:a[1],c:a[2],p,nx:b?b[0]:0,k:b?(p-a[0])/(b[0]-a[0]):1,nn:b?b[1]:''}};
