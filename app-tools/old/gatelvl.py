"""死守城门：第 11 关「老城墙」，战锤将军第一次派得上用场。只改商业版。
   另外：军粮不够时说清楚差多少、粮仓装不装得下；打完说清楚谁打倒最多、城门第一次是被谁打到的。"""
def rules(s,rp):
    s=rp(s,"['cat',6,3,12]]]}];","['cat',6,3,12]]]},\n {n:'老城墙',bg:1,t:'敌人先慢慢来，最后一大群一起压上来。军粮怎么花，你决定。',w:W11}];")
    s=rp(s,"const LV=[","""/* 第 11 关：两段慢的，让人有空存军粮；中间一小队逼你别只顾着存；最后一大群挤在一起，值得一锤，也值得捏一个巨人 */
const W11=[[['granny',8,2.6,1],['pig',1,1,10],['octo',1,1,16]],[['pig',2,7,0],['granny',8,2.2,3],['pumpkin',4,2,8],['octo',3,3,12]],[['knight',2,3,5],['pumpkin',5,1,10],['granny',26,.18,16],['pig',3,.6,19],['pumpkin',5,.7,23],['granny',18,.2,34],['pumpkin',4,.6,36],['octo',5,.5,37],['knight',2,1,38]]];
const LV=[""")
    s=rp(s,"2.75,2.95]","2.75,2.95,3.8]")
    # 记下来：谁打倒了多少、城门第一次是谁打到的
    s=rp(s,"if(v.s){B.kill++;B.coin+=","if(v.s){const w_=!by?'':by.gi?'giant':by.hero?'hero':by.k;if(w_&&!by.s){B.kc=B.kc||{};B.kc[w_]=(B.kc[w_]||0)+1}B.kill++;B.coin+=")
    s=rp(s,"function gate(B,d,by){if(B.over)return;B.g-=d;","function gate(B,d,by){if(B.over)return;if(!B.fg&&by&&(by.k||by.boss))B.fg=[by.k,B.wv+1,by.boss||0];B.g-=d;")
    # 还差多少军粮、粮仓够不够大
    s=rp(s,"const smalls=B=>","""function lack(B,k){const c=TR[k].c,m=jMax(B);if(B.cd[k]>3&&B.j>=c)return TR[k].n+'还要等 '+Math.ceil(B.cd[k])+' 秒';if(c>m){let n=0,x=m;while(x<c&&n<6){x+=40;n++}return`${TR[k].n}要 ${c} 军粮，粮仓现在最多装 ${m}。再按 ${n} 次「加快」就装得下`}if((c-B.j)/jRate(B)>2)return'还差 '+Math.ceil(c-B.j)+' 军粮，大约 '+Math.ceil((c-B.j)/jRate(B))+' 秒';return''}
const smalls=B=>""")
    return s

def view(s,rp):
    # 关卡不再写死十关
    s=rp(s,"$('go').innerHTML=S.lv>=10?'选关卡'","$('go').innerHTML=S.lv>=LV.length?'选关卡'")
    s=rp(s,"S.lv>=10?levels():prep('st',S.lv)","S.lv>=LV.length?levels():prep('st',S.lv)")
    s=rp(s,"${mode==='st'&&w&&lvN<9?'下一关'","${mode==='st'&&w&&lvN<LV.length-1?'下一关'")
    s=rp(s,"l=mode==='st'&&w&&lvN<9?lvN+1:lvN;","l=mode==='st'&&w&&lvN<LV.length-1?lvN+1:lvN;")
    s=rp(s,"(mode==='st'&&lvN===9?'十关全部守住！':'守住了！')","(mode==='st'&&lvN===9?'十关全部守住！':mode==='st'&&lvN===10?'老城墙守住了！':'守住了！')")
    # 选兵页：这一关的提醒；将军有了却没带，说一声（不替他换）
    s=rp(s,"</h2>${m==='end'?'<p>一波接一波","</h2>${m==='st'&&LV[l].t?`<p>${LV[l].t}</p>`:''}${m==='end'?'<p>一波接一波")
    # 点了却叫不出来：说清楚差在哪
    s=rp(s,"nope(c.e,'')}","{const n_=CO&&!CO.host?'':lack(B,k);nope(c.e,n_);if(/加快/.test(n_)){const j_=$('ju');j_.classList.remove('hint');void j_.offsetWidth;j_.classList.add('hint')}}}")
    # 贵过粮仓上限的兵，牌上直接标出来
    s=rp(s,"c.e.classList.toggle('off',B.j<TR[c.k].c||l>0)}","c.e.classList.toggle('off',B.j<TR[c.k].c||l>0);const big_=TR[c.k].c>jMax(B)?1:0;if(c.big!==big_){c.big=big_;c.e.classList.toggle('cap',!!big_);if(big_)c.e.dataset.cap='粮仓只装 '+jMax(B)}else if(big_)c.e.dataset.cap='粮仓只装 '+jMax(B)}")
    # 战报：只写真的发生的
    s=rp(s,"${!w&&mode!=='end'?`<p class=\"tp\">${tip()}</p>`:''}<div class=\"up2\">","${rep()}${!w&&mode!=='end'?`<p class=\"tp\">${tip()}</p>`:''}<div class=\"up2\">")
    s=rp(s,"const tip=()=>B.h.rv!=null","""const rep=()=>{const K=B.kc||{},nm=k=>k==='giant'?(B.sw?'白骨巨人':'铁巨人'):k==='hero'?'你自己':TR[k]?TR[k].n:'',L=Object.keys(K).filter(nm).sort((a,b)=>K[b]-K[a]),o=[];if(L.length)o.push(`打倒最多的是<b>${nm(L[0])}</b>，${K[L[0]]} 个`+(K.dave&&L[0]!=='dave'?`；战锤将军砸倒 ${K.dave} 个`:''));if(B.fg&&TR[B.fg[0]])o.push(`城门第一次挨打在第 ${B.fg[1]} 波，是<b>${B.fg[2]?'boss ':''}${TR[B.fg[0]].n}</b>`);else if(B.over>0&&!B.fg)o.push('城门一下都没被打到');return o.length?`<p class="rp">${o.join('<br>')}</p>`:''};
const tip=()=>B.h.rv!=null""")
    s=rp(s,"</style>",""".rp{font-size:14px!important;line-height:1.6!important;margin:8px 0!important}.cd.cap:after{content:attr(data-cap);position:absolute;left:3px;right:3px;top:32%;background:#a8231a;color:#fff;font:900 10.5px/1.3 var(--f,sans-serif);border-radius:6px;padding:2px 0;text-align:center;z-index:2}.cd{position:relative}#ju.hint{animation:juh .5s ease-in-out 3}@keyframes juh{50%{transform:scale(1.12);filter:brightness(1.35)}}
</style>""") if s.count("</style>")==1 else s
    return s
