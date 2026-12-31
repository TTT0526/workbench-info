"""大战僵尸：第二批武器、道具、宝箱、接着打。"""
CSS=r"""<style>
.far{position:relative;height:16px;border-radius:99px;background:#e6d4b4;margin:10px 6px 20px;box-shadow:inset 0 2px 4px rgba(80,40,0,.3)}.far i{position:absolute;inset:0 auto 0 0;border-radius:99px;background:linear-gradient(#ffc85a,#f0641e)}.far u{position:absolute;top:50%;transform:translate(-50%,-50%);font-size:21px;text-decoration:none}
.unl{border-radius:16px;padding:9px 14px;margin:6px 0;background:linear-gradient(#8a5af0,#5a2fc0);color:#fff;box-shadow:0 3px 0 #3a1c8a}.unl b{display:block;font-size:18px;font-weight:900}.unl small{font-size:14px;font-weight:700}.unl.nx{background:#efe0c4;color:#5a3a1c;box-shadow:none;padding:6px 12px}.unl.nx b{display:inline;font-size:15px}
.cs3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:10px}.cs3 button{border:0;border-radius:20px;background:linear-gradient(#fff,#ffe6b8);box-shadow:0 5px 0 #c98a3a,inset 0 0 0 3px #ffd27a;padding:10px 4px 12px;font:900 15px/1.25 var(--f,system-ui);color:#4a2008}.cs3 img{width:min(92px,80%);aspect-ratio:1;object-fit:contain;display:block;margin:0 auto 4px;animation:csb 1s infinite alternate ease-in-out}.cs3 button:nth-child(2) img{animation-delay:-.4s}@keyframes csb{to{transform:translateY(-7px) rotate(3deg)}}.cs3 .me{background:linear-gradient(#fff6c8,#ffc83a);transform:scale(1.06)}.cs3 .no{opacity:.55}
#bkb .lk span{opacity:.5}#bkb .lk em{font:800 12.5px/1.3 system-ui;color:#a04a1c;white-space:nowrap}
</style>"""
def view(s,rp):
    g=open('app-tools/zombieguns.js',encoding='utf-8').read()
    s=rp(s,"const bolts=[];",g+"const bolts=[];")
    s=rp(s,"weapons(dt)}\n","weapons(dt);wx(dt)}\n")
    s=rp(s,"  const gn=st==='play'&&wl.goose","  drawX(now);const gn=st==='play'&&wl.goose")
    s=rp(s,"for(const k in WP){const w=WP[k],l=wl[k]||0;","for(const k in WP){if(!isO(k))continue;const w=WP[k],l=wl[k]||0;")
    s=rp(s,"for(const k in PA){const p=PA[k],l=pl[k]||0;","for(const k in PA){if(!isO(k))continue;const p=PA[k],l=pl[k]||0;")
    s=rp(s,"w:W_.length<3?7:3.5}","w:(W_.length<3?7:3.5)*(UNL[k]&&UNL[k]===S.n-1?2.4:1)}")
    s=rp(s,"!l&&W_.length<5&&!ch","!l&&W_.length<6&&!ch");s=rp(s,"!l&&P_.length<5&&!ch","!l&&P_.length<6&&!ch")
    s=rp(s,"xp+=MDE==='wild'?v*3:v;","xp+=(MDE==='wild'?v*3:v)*(1+.1*(pl.book||0));")
    s=rp(s,"function die(q){q.dead=true;kills++;","function die(q){q.dead=true;kills++;if(pl.candy&&P.hp>0&&Math.random()<.035*pl.candy)P.hp=Math.min(P.max,P.hp+2);")
    s=rp(s,"hurtT=.45;d=Math.max(1,","hurtT=.45;if(pl.spike){ring(HX,HZ,1.9,0x7aff6a,.25);near(HX,HZ,1.5,(q,a,b)=>hit(q,10+12*pl.spike,a,b,9))}d=Math.max(1,")
    s=rp(s,"$('bbk').addEventListener('click',openO('bk'))","$('bbk').addEventListener('click',openO('bk',lockB))")
    s=rp(s,"function start(n,tu){if(!ready||st==='play'||!S.own.includes(S.ch))return;","function start(n,tu){if(!ready||st==='play'||!S.own.includes(S.ch))return;EX.length=0;CPT=null;SG.used=0;")
    s=rp(s,"function finish(win){st='res';","function finish(win){const n0=S.n;st='res';")
    s=rp(s,"t>=dur?'就差僵尸王了！加点属性再来。':'撑了 '+fmt(t)+'，还差 '+fmt(dur-t)+'。加点属性再来。'","farT()")
    s=rp(s,"E.querySelector('.rows').innerHTML=`<div>","E.querySelector('.rows').innerHTML=(win?'':farUI())+unlT(n0)+`<div>")
    s=rp(s,"$('rn').textContent=win?'打第 '+(night+1)+' 夜':'再来一次';$('rn').dataset.n=win?night+1:night;$('res').hidden=false}","const cp=!win&&CPT&&!SG.used;$('rn').textContent=win?'打第 '+(night+1)+' 夜':cp?'从第 '+(CPT.i+1)+' 段接着打':'再来一次';$('rn').dataset.cp=cp?1:'';$('rn').dataset.n=win?night+1:night;if(win&&!bot)chestUI(()=>$('res').hidden=false);else $('res').hidden=false}")
    s=rp(s,"selN=+$('rn').dataset.n;st='title';start(selN)}","selN=+$('rn').dataset.n;if($('rn').dataset.cp){$('res').hidden=true;resume();return}st='title';start(selN)}")
    s=rp(s,"seqOf(selN).map(i=>PLC[i].n.slice(-2)).join('→')","(q=>q.length>3?q[0]+'→'+q[1]+'→…→'+q[3]:q.join('→'))(seqOf(selN).map(i=>PLC[i].n.slice(-2).replace('乐场','乐园')))")
    i=s.index('</head>');return s[:i]+CSS+s[i:]
