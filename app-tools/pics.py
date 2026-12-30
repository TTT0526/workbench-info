"""选择页全部放真的照片，并给每个游戏写「按住看说明」的资料。"""
CSS={
'gary':""".phi{display:block!important;width:100%!important;height:auto!important;aspect-ratio:1/1;border-radius:11px!important;background:#f3dcb4 center 22%/cover;margin:0 0 5px}#hats .phi{background-position:center 40%}#vehs .phi{background-position:center 60%}#scs button{padding:5px 5px 9px!important}#scs .phi{aspect-ratio:3/2;background-position:center}#chs .phi{background-size:cover;background-position:center}""",
'gary-ball':""".mpg{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important}.mpg button{padding:0 0 8px!important;background-size:cover!important}.mpg i.phi{display:block;aspect-ratio:3/2;background:center/cover;margin-bottom:6px}.mpg .lk{filter:none!important}.mpg b{font-size:15.5px!important}.mpg small{font-size:11px!important}""",
'gary-gate':""".lg{grid-template-columns:repeat(2,1fr)!important;gap:10px!important}.lg button{padding:0 0 8px!important;overflow:hidden;min-height:0!important}.lg .phi{display:block;aspect-ratio:16/9;background:center 60%/cover;margin-bottom:5px}.lg b{font-size:17px!important}.lg small{font-size:13px!important}.lg .lk{opacity:1!important}""",
}
T={}
T['gary']="""window.TIPS=el=>{const b=el.closest('#chs button,#outs button,#hats button,#vehs button,#scs button,#skl>*,#ups>div,#sk');if(!b)return;const h=b.parentElement.id,i=+b.dataset.i,C=['#8a93a0','#2f86e0','#9a4fe0','#f08a1a','#e8386a'],P='../pic/',pr=(o,own)=>own?'已经有了':o.p>0?o.p.toLocaleString('en-US')+' 橘子':'看按钮上写的条件';
 if(b.id==='sk'){const s=SK[S.ch];return s&&{t:s.n,e:s.e,d:s.d+'。按一下就用，用完要等它转好。',s:[['要等',s.cd+' 秒']]}}
 if(h==='chs'){const c=CHARS.find(x=>x.k===b.dataset.k),s=SK[c.k];return{t:c.n,p:'../av/'+c.k+'.webp',ct:1,r:RAR[c.r],c:C[c.r],d:AB[c.k]||'',s:[['技能',s?s.n:''],['技能做什么',s?s.d:''],['加成',bTx(c.b).join('、')||'没有'],['多少钱',pr(c,S.chOwn.includes(c.k))]]}}
 if(h==='outs'||h==='hats'){const H=h==='hats',o=(H?HATS:OUT)[i],p=PAIR.find(q=>q[H?2:1]===i);return{t:o.n,p:PIC(H?'hat':'out',i),ct:1,tl:1,e:o.e,r:RAR[o.r],c:C[o.r],s:[['加成',bTx(o.b).join('、')||'没有'],p?['配一对',(H?OUT[p[1]].n:HATS[p[2]].n)+'：'+bTx(p[3]).join('、')]:0,['多少钱',pr(o,(H?S.own:S.outOwn).includes(i))]]}}
 if(h==='vehs'){const o=VEH[i];return{t:o.n,p:PIC('veh',i),ct:1,tl:1,r:RAR[o.r],c:C[o.r],d:'跑的时候点两下就骑上去。',s:[['本事',vTx(o).join('、')],['你有',vqN(i)+' 个'],['多少钱',o.p+' 橘子一个']]}}
 if(h==='scs'){const o=SCN.find(x=>x.k===b.dataset.k);return o?{t:o.n,p:P+'run-'+o.k+'.webp',d:'换个地方跑，房子、树和天空都不一样，难度一样。',s:[['多少钱',o.p?pr(o,S.scOwn.includes(o.k)):'免费']]}:{t:'每局换一个',e:'🎲',d:'每一局从你有的场景里随便挑一个。'}}
};function PIC(k,i){return'../pic/'+k+'-'+i+'.webp'}function phi(k,i){return PIC(k,i)?`<i class="phi" style="background-image:url(${PIC(k,i)})"></i>`:''}
"""
T['gary-ball']="""window.TIPS=el=>{const b=el.closest('.mpg button,#cs .bgr>div,#bl .bgr>div,#up .rows>div,#skill,#sk');if(!b)return;const k=(b.querySelector('[data-k]')||b).dataset.k;
 if(b.closest('.mpg')){const i=+b.dataset.i,P=PLC[i];return{t:P.n,p:'../pic/ball-'+i+'.webp',d:'三种难度各有三颗星，越大、越快就越多星。',s:[['你的星星',[0,1,2].map(d=>sta(i,d)).join(' + ')+' 颗'],P.need?['要几颗星才开',P.need+' 颗（你有 '+stars()+'）']:0,P.hd?['难度','比小镇难 '+Math.round(P.hd*100)+'%']:0]}}
 if(b.closest('#cs')){const c=CH.find(x=>x.k===k);return{t:c.n,p:'../av/'+c.k+'.webp',ct:1,r:RAR[c.r],c:RC[c.r],d:c.si+' '+c.s+'：'+c.d,s:[['技能要等',c.cd+' 秒'],['加成',c.b?bnT(c.b,'、'):'没有'],['多少钱',S.own.includes(k)?'已经有了':c.c<0?c.need:c.c+' 橘子']]}}
 if(b.closest('#bl')){const c=BL.find(x=>x.k===k),v=b.querySelector('canvas');return{t:c.n,p:v?v.toDataURL():'',ct:1,r:RAR[c.r],c:RC[c.r],s:[['加成',bnT(c.b,'、')||'没有'],['多少钱',S.bo.includes(k)?'已经有了':c.c<0?c.need:c.c+' 橘子']]}}
 if(b.closest('#up')){const a=ATT[[...b.parentElement.children].indexOf(b)],l=S.at[a.k]||0;return{t:a.n,e:a.i,d:a.d,s:[['现在',l+' / '+a.m+' 级'],l<a.m?['下一级',cost(a)+' 橘子']:0]}}};
"""
T['gary-zombie']="""window.TIPS=el=>{const b=el.closest('#cds button,#up .rows>div,#hc');if(!b)return;
 if(b.id==='hc'){const c=CH[selC],w=WP[c.w];return{t:c.n,p:'../av/'+c.k+'.webp',ct:1,d:c.d,s:[['武器',w.i+' '+w.n],['武器满级',w.d[5]],['进化成',w.e+'（要配 '+PA[w.p].n+'）'],['多少钱',S.own.includes(c.k)?'已经有了':c.c+' 橘子']]}}
 if(b.closest('#up')){const a=ATT[[...b.parentElement.children].indexOf(b)],l=S.at[a.k]||0;return{t:a.n,e:a.i,d:a.d,s:[['现在',l+' / '+a.m+' 级'],l<a.m?['下一级',cost(a)+' 橘子']:0]}}
 const o=cur[+b.dataset.i];if(o.t==='w'){const w=WP[o.k];return{t:w.n,e:w.i,d:o.d,s:[...w.d.map((x,i)=>[(i+1)+' 级',x]),['进化成',w.e+'（要配 '+PA[w.p].n+'）']]}}if(o.t==='p'){const w=Object.values(WP).filter(x=>x.p===o.k);return{t:o.n,e:o.i,d:PA[o.k].d,s:[['现在',(pl[o.k]||0)+' 级'],['能让谁进化',w.map(x=>x.i+x.n).join('、')]]}}return{t:o.n,e:o.i,d:o.d}};
"""
T['gary-stall']="""window.TIPS=el=>{const b=el.closest('#ups>div,#skn button,#btns button,#panel button');if(!b)return;
 if(b.closest('#ups')){const u=UPS[[...b.parentElement.children].indexOf(b)],l=lv(u.k);return{t:u.n,e:'⬆️',d:u.d,s:[['现在',l+' / '+u.c.length+' 级'],...u.c.map((c,i)=>['第 '+(i+1)+' 级',i<l?'已经有了':c+' 橘子'])]}}
 if(b.closest('#skn')){const k=SKN[+b.dataset.i];return{t:k[0]+'摊子',e:`<i style="display:inline-block;width:100px;height:64px;border-radius:14px 14px 4px 4px;background:repeating-linear-gradient(90deg,#${k[1].toString(16).padStart(6,'0')} 0 20px,#fff 20px 40px)"></i>`,d:'换摊子棚子的颜色，只是好看，不影响赚钱。',s:[['多少钱',S.so.includes(+b.dataset.i)?'已经有了':k[2]+' 橘子']]}}};
"""
T['gary-cards']="""window.TIPS=el=>{if(el.closest('#hot'))return{t:'炸裂时刻',e:'💥',d:'攒满 100% 就能按：这一回合每张牌打两次，再多 2 次行动、摸 2 张牌。',s:[['合成','＋6%，合成 ★★★ ＋12%'],['出牌','＋3%，大招 ＋9%'],['打倒敌人','＋7%']]};const b=el.closest('#chs .chl>div,#chs .slt button,#att .rows>div,#door [data-k],#rel [data-k],.rlb,[data-rl]');if(!b)return;
 if(b.closest('#chs')){const c=b.dataset.s!=null?chO(S.team[+b.dataset.s]):CH[[...b.parentElement.children].indexOf(b)],l=S.lv[c.k]||1;return{t:c.n,p:'../av/'+c.k+'.webp',ct:1,r:RAR[c.r],c:RC[c.r],s:[...c.a.map((a,j)=>[a[1]+' '+a[0]+(j===2?'（大招）':''),String(desc(c.k,j)).replace(/<[^>]+>/g,'')]),['等级',l+' 级'],['多少钱',S.own.includes(c.k)?'已经有了':c.c<0?'打到第 '+c.nd+' 层':c.c+' 橘子']]}}
 if(b.closest('#att')){const a=AT[[...b.parentElement.children].indexOf(b)],l=S.at[a[0]]||0;return{t:a[1],e:a[2],d:a[3],s:[['现在',l+' 级'],l<AMX?['下一级',atC(l)+' 橘子']:0]}}
 const r=rlO(b.dataset.k||b.dataset.rl);if(r)return{t:r[1],e:r[2],r:RAR[r[3]],c:RC[r[3]],d:r[5],s:[['最多叠',r[4]+' 个']]};const d=DR[b.dataset.k];if(d)return{t:d[1],e:d[0],d:d[2]}};
"""
T['gary-chess']="""window.TIPS=el=>{const b=el.closest('#shop .sc[data-i],#trs button,#its button,#bk .ps>span');if(!b)return;if(b.closest('#bk')){const n=b.querySelector('small').textContent,p=PC.find(z=>z.n===n);if(!p)return;b.dataset.k=p.k}const U=k=>{const p=PO[k],r=rol(p);return{t:p.n,p:'../av/'+k+'.webp',ct:1,r:p.t+' 费',c:TCOL[p.t],d:p.sk[1]+' <b>'+p.sk[0]+'</b>：'+p.sk[2],s:[['普通攻击',p.a[0]+'：'+p.a[1]],['适合',r[0]+'，'+(farQ(p)?'远程':'近战')+'，'+r[2]],['羁绊',TR[p.o][1]+TR[p.o][0]+'、'+TR[p.j][1]+TR[p.j][0]],['搭档',PC.filter(z=>z.d===p.d&&z.k!==k).map(z=>z.n).join('、')]]}};
 if(b.closest('#bk'))return U(b.dataset.k);
 if(b.closest('#shop'))return U(me().shop[+b.dataset.i]);
 if(b.closest('#trs')){const c=TR[b.dataset.t];return{t:c[0],e:c[1],d:'场上有几个这种角色，就有对应的加成。',s:c[2].map((n,i)=>[n+' 个',c[3][i]])}}
 if(b.closest('#its')){const t=IT_[me().items[+b.dataset.i]];return{t:t[0],e:t[1],r:ITN[t[3]],c:ITC[t[3]],d:t[2]+'。拖到角色身上就装上。'}}};
"""
T['gary-gate']="""window.TIPS=el=>{const b=el.closest('.lg button,.tc,.ug button');if(!b)return;const img=b.querySelector('img');
 if(b.closest('.lg')){const i=+b.dataset.i,l=LV[i],W={};for(const w of l.w)for(const q of w)W[q[0]]=(W[q[0]]||0)+q[1];return{t:'第 '+(i+1)+' 关　'+l.n,p:'../pic/gate-'+i+'.webp',d:i>S.lv?'先打赢前一关就能玩。':'守住城门，把每一波都打完就赢。',s:[['一共几波',l.w.length+' 波'],['会来',Object.keys(W).map(k=>TR[k]?TR[k].n:'').filter(Boolean).join('、')]]}}
 if(b.closest('.ug')){const u=UPS[+b.dataset.i],l=S.up[u[0]]||0;return{t:u[2],e:ic(u[1]),d:'每升一级 '+u[3]+'，一直有效。',s:[['现在',l+' / '+UMAX+' 级'],l<UMAX?['下一级',upC(l)+' 金币']:0]}}
 const k=b.dataset.k,H=b.closest('.hx'),D=H?HERO[k]:TR[k];if(!D)return;return{t:D.n,p:img&&img.src,ct:1,d:D.d,s:[D.c?['要多少军粮',D.c]:0,['血量',D.hp],['攻击',D.at],['打多远',D.rg<4&&!D.far?'近战':'远程'],D.cd?['隔多久能再叫',D.cd+' 秒']:0]}};
"""
def view(g,s,rp):
    A={'gary':'const itemB=(','gary-ball':'function upUI(){','gary-zombie':'function upUI(){','gary-stall':'function shopUI(){','gary-cards':'function atUI(){','gary-chess':'function trUI(','gary-gate':'function levels(){'}[g]
    i=s.rindex('\n',0,s.index('\n'+A if '\n'+A in s else A)+1)+1;s=s[:i]+T[g]+s[i:]
    if g in CSS:s=s.replace('</style>',CSS[g]+'\n</style>',1)
    if g=='gary':
        s=rp(s,"<u>${RAR[o.r]}</u><em>${o.e}</em><b>${o.n}</b><s>${bTx(o.b)","<u>${RAR[o.r]}</u>${phi(kind,i)||`<em>${o.e}</em>`}<b>${o.n}</b><s>${bTx(o.b)")
        s=rp(s,"<u>${RAR[c.r]}</u><em>${c.e}</em><b>${c.n}</b><i class=\"ab\"","<u>${RAR[c.r]}</u><i class=\"phi\" style=\"background-image:url(../av/${c.k}.webp)\"></i><b>${c.n}</b><i class=\"ab\"")
        s=rp(s,"<u>${RAR[o.r]}</u><em>${o.e}</em><b>${o.n}</b><s>${vTx(o)","<u>${RAR[o.r]}</u>${phi('veh',i)}<b>${o.n}</b><s>${vTx(o)")
        s=rp(s,"<b style=\"font-size:22px;display:block\">${o.e}</b>${o.n}<br>${lab('sc'","<i class=\"phi\" style=\"background-image:url(../pic/run-${o.k}.webp)\"></i>${o.n}<br>${lab('sc'")
    if g=='gary-ball':s=rp(s,"<i>${P.e}</i><b>${P.n}</b><small>${lk?","<i class=\"phi\" style=\"background-image:url(../pic/ball-${i}.webp)\"></i><b>${P.n}</b><small>${lk?")
    if g=='gary-gate':s=rp(s,"${i===S.lv?' cu':''}\"><b>","${i===S.lv?' cu':''}\"><i class=\"phi\" style=\"background-image:url(../pic/gate-${i}.webp)\"></i><b>")
    return s
