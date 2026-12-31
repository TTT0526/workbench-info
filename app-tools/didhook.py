"""每个游戏一局结束时，把成绩报给「今天的任务」。"""
H={
'gary':[("if(window.HOW)HOW.xp(MDE?20","APP.did({d:dist,o:oranges});if(window.HOW)HOW.xp(MDE?20"),("home();HOW.xp(35+","home();APP.did({d:n.d||0,o:gb});HOW.xp(35+")],
'gary-stall':[("HOW.xp(20+n*18","APP.did({st:n},{w:n>0?1:0});HOW.xp(20+n*18"),("HOW.xp(30+sn*22","APP.did({st:sn},{w:sn>0?1:0});HOW.xp(30+sn*22")],
'gary-zombie':[("st='res';HOW.xp(18+","st='res';APP.did(0,{k:kills,w:win?1:0});HOW.xp(18+"),("S.bank+=o;HOW.xp(15+Math.min(130,t*.5),m)","S.bank+=o;APP.did(0,{k});HOW.xp(15+Math.min(130,t*.5),m)")],
'gary-ball':[("HOW.xp(20+[45,30,20,12,8][p-1]","APP.did({z:sz},{f:p<3?1:0});HOW.xp(20+[45,30,20,12,8][p-1]"),("HOW.xp(40+[60,42,30,22,16][p-1]","APP.did({z:sz},{f:p<3?1:0});HOW.xp(40+[60,42,30,22,16][p-1]"),("S.bank+=o;HOW.xp(15+Math.min(130,t*.5),m)","S.bank+=o;APP.did({z:sz});HOW.xp(15+Math.min(130,t*.5),m)")],
'gary-chess':[("HOW.xp([0,140,110,90,75,60,50,42,35][pl]+G.round*2)","APP.did(0,{f:pl<5?1:0});HOW.xp([0,140,110,90,75,60,50,42,35][pl]+G.round*2)")],
'gary-gate':[("function finish(){if(CO)return coEnd();const w=B.over>0,","function finish(){if(CO)return coEnd();const w=B.over>0;APP.did(0,{w:w?1:0,v:B.wv||0});const "),("off('pk');off('pz');const w=B.over>0,","off('pk');off('pz');const w=B.over>0;APP.did(0,{w:w?1:0,v:B.wv||0});const ")]}
def view(g,s,rp):
    for a,b in H.get(g,[]):s=rp(s,a,b)
    return s
