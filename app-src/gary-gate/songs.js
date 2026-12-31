/* 死守城门的曲子：首页、备战、七个地区、夜袭、反攻、大王、无尽、每日、赢、输。旋律都是自己写的 */
(()=>{const G=window.GM;if(!G)return;const{SG,sec}=G;
/* 首页：城门伸懒腰，军乐队在练习 */
SG.ga_home={g:-5.6,key:0,o:-12,b:[92,96,100],sw:.08,ld:['brass','whis','harp','flute'],cp:['harp','x...x.x.x...x.x.','1.2.3.2.1.2.3.4.'],bs:['up','R...5...R...5...','R...5...8...5.a.'],ar:'bell',pd:'str',dr:{s:['x..xx.x.x..xx.xx'],k:['x.......x.......'],t:['x...o...x...o...'],S:['..o...o...o...o.']},
 A:sec('C|F|C|G|C|Am|F G|C',"g2 c'2 e'3 d'|c' a f2 a4|g e g c' e'2 c'2|d'6 .2|c'2 g2 e'3 d'|c' b a2 e'4|f a c' a g b d' b|c'4 .4"),
 B:sec('Am|Em|F|C|Dm|G|C|G',"a2 e'2 c'2 a2|b2 g2 e4|a c' f'2 e' d' c'2|g6 .2|d' f' d' a f2 a2|g b d' g' f' d' b2|e' g' e' c' g2 e'2|d'4 g4")};
/* 备战：摸着地图商量 */
SG.ga_prep={g:-5.2,key:-3,o:-12,b:[88,94,100],ld:['gtr','flute','vib'],cp:['pizz','1...3...2...3...','1.2.3...2.1.3...'],bs:['up','R.......5.......','R.....5.R...5...'],ar:'harp',pd:'pad',dr:{S:['x.o.x.o.x.o.x.oo'],r:['....x.......x.x.'],k:['x.......x.......'],T:['..............o.']},
 A:sec('Am|G|F|E7|Am|C|Dm|E7',"a c' e' c' b2 a2|g b d' b g4|f a c' a f2 e2|g#4 b4|a c' e' a' g'2 e'2|e' d' c' g c'4|d' f' d' a b2 a2|g# b e' d' b4"),
 B:sec('F|G|Am|Am|F|G|C|E7',"c'3 a c'2 f'2|d'3 b d'2 g'2|e'2 c' b a4|a6 .2|f' e' c' a c'2 a2|g' f' d' b d'2 b2|c' e' g' e' c'4|b2 g#2 e4")};
/* 橘子村 */
SG.ga_r0={g:-6.6,key:2,o:-12,b:[104,122,134],ld:['brass','flute','brass','whis'],cp:['str','x...x...x...x...','x..x..x.x..x..x.'],bs:['bass','R...5...R...5...','R.R.5.R.8.5.R.a.'],b2:'syn',ar:'harp',pd:'str',dr:{K:['x.......x.......','x..x....x.x.....'],s:['....x..x....x.xx'],t:['x...x...x...x...'],T:['..........x.....']},
 A:sec('C|G|Am|F|C|G|F G|C',"c' c' g c' e'2 c'2|d' d' b d' g'4|e' d' c' b a2 e'2|c' a f a c'4|g' e' c' e' g'2 e'2|d' b g b d'2 g2|a c' f' a' g' f' d' b|c'4 .4"),
 B:sec('Am|F|G|C|Am|Dm|G|G',"e'3 e' d' c' a2|f'3 e' c'2 a2|g' f' d' b g2 b2|e'2 c'2 g4|a' g' e' c' a2 c'2|f' e' d' a f2 a2|b2 d'2 g'3 f'|d'4 .4"),
 C:sec('F|C|G|Am|F|C|G|G',"a c' a f c'2 a2|g c' g e c'2 g2|b d' b g d'2 b2|c'2 e'2 a4|f' f' e' c' a2 c'2|e' e' d' c' g2 c'2|d' e' f' d' b2 d'2|g'4 d'4")};
/* 雪人关：铃铛和重步子 */
SG.ga_r1={g:-6.2,key:5,o:-12,b:[96,116,130],ld:['bell','flute','str','brass'],cp:['harp','1.3.2.3.1.3.2.3.','x..x..x.x.x.x...'],bs:['bass','R.......5.......','R..R..5.R..R..5.'],b2:'syn',ar:'box',pd:'str',dr:{t:['x.x.x.x.x.x.x.x.'],K:['x.......x.......','x..x..x.x.......'],s:['....x.......x..o'],S:['xoxoxoxoxoxoxoxo']},
 A:sec('Am|Em|F|C|Dm|Am|E7|Am',"e' a' e' c' a2 c'2|b e' b g e4|a c' f' c' a2 f2|g2 c'2 e'4|d'2 a2 f'2 d'2|c'2 a2 e'4|g# b d' b e'2 g#2|a4 .4"),
 B:sec('F|G|C|Am|F|G|E7|E7',"f'2 c'2 a2 c'2|g'2 d'2 b2 d'2|e' g' e' c' g2 c'2|e'6 .2|a' g' f' c' a2 c'2|b' a' g' d' b2 d'2|g#'2 e'2 b2 d'2|e'4 .4"),
 C:sec('Dm|Am|F|C|Dm|Am|E7|E7',"d'3 a f'2 d'2|c'3 a e'2 c'2|a f a c' f'2 c'2|g e g c' e'4|f' d' a d' f'2 a'2|e' c' a c' e'2 a'2|b2 e'2 g#'2 b'2|e'4 .4")};
/* 臭沼泽：一扭一扭 */
SG.ga_r2={g:-6.2,key:-2,b:[96,114,128],sw:.14,ld:['pizz','organ','mar','brass'],cp:['pizz','..x...x...x...x.','x..x.x..x..x.x..'],bs:['up','R...5...R.a.5...','R.R.5.8.R.5.a.a.'],b2:'syn',ar:'mar',pd:'pad',dr:{k:['x.......x..o....','x..x....x..x....'],r:['..x..x....x..x..'],w:['x.....x.....x...'],S:['x.xxx.xxx.xxx.xx'],s:['....x.......x...']},
 A:sec('Am|Am|F|E7|Am|Dm|E7|Am',"a . a c' b2 g#2|a e a c' e'4|f . f a g2 f2|e g# b g# e4|c' . c' e' d'2 c'2|d' a f a d'4|b . b d' c'2 b2|a4 .4"),
 B:sec('Dm|Am|E7|Am|Dm|Am|B7|E7',"f' . d' . a2 f2|e' . c' . a4|b d' b g# e2 g#2|c'2 b2 a4|d' f' a' f' d'2 a2|c' e' a' e' c'4|b2 d#'2 f#'2 b2|e'4 .4")};
/* 大沙漠：驼铃 */
SG.ga_r3={g:-5.8,key:-5,b:[92,112,126],ld:['koto','flute','lead','koto'],cp:['gtr','1..2..3.1..2..3.','x..x..x...x.x.x.'],bs:['bass','R.....R.5.......','R..R..R.5..5..a.'],b2:'syn',ar:'harp',pd:'str',dr:{L:['x..x..x.x..x....','x..x..x.x.xx....'],H:['....x......x..x.','..x...xo..x..x.x'],t:['x.x.x.x.x.x.x.x.'],k:['x.......x.......']},
 A:sec('C|C#|C|C|Bbm|C#|C|C',"c' e' g'2 f' e' c'2|c#' f' g#'2 f' c#' g#2|g c' e' c' g2 e2|c'6 .2|a# c#' f'2 e' c#' a#2|g#2 c#'2 f'4|e' f' e' c#' c'2 g2|c'4 .4"),
 B:sec('Fm|C|C#|C|Fm|Bbm|C|C',"c'2 f' g' g#'2 f'2|e'3 c' g4|f' c#' g# c#' f'2 g#'2|g'6 .2|g#' g' f' c' g#2 c'2|a#' g#' f' c#' a#2 c#'2|e' g' e' c#' c'2 e'2|g'4 c'4")};
/* 空中城：飞起来 */
SG.ga_r4={g:-6.6,key:4,o:-12,b:[104,126,140],ld:['str','whis','lead','bell'],cp:['ep','x..x..x.x..x..x.','x.x..x..x.x..x..'],bs:['syn','R.......5.......','R.R.R.R.5.5.5.5.'],b2:'syn',ar:'bell',pd:'voc',dr:{K:['x...x...x...x...'],c:['....x.......x...'],h:['..x...x...x...x.','x.x.x.x.x.x.x.xx'],o:['......x.......x.']},
 A:sec('F|G|Em|Am|F|G|C|C',"a2 c'2 f'3 g'|b2 d'2 g'4|g' e' b e' g'2 e'2|c'6 .2|a' g' f' c' a2 f'2|g' f' d' b g2 d'2|e' g' c' e' g'2 e'2|c'4 .4"),
 B:sec('Am|F|C|G|Am|F|Dm|G',"e'4 a'2 g'2|f'4 c'2 f'2|g'3 e' c'2 e'2|d'6 .2|a' e' c' e' a'2 b'2|a' f' c' f' a'2 g'2|f'2 d'2 a'2 f'2|g'4 b'4")};
/* 火山口：石头在滚 */
SG.ga_r5={g:-6.4,key:-4,o:-12,b:[108,128,142],ld:['organ','brass','lead','organ'],cp:['str','x.x...x.x.x...x.','x..xx.x.x..xx.x.'],bs:['syn','R.R...R.R.R...a.','R.RR.RR.R.RR.5a.'],b2:'syn',ar:'chip',pd:'brass',dr:{K:['x..x..x.x..x..x.','x.xx..x.x.xx..x.'],s:['....x.......x...','....x..o....x.oo'],T:['x..x..x..x..x.x.'],h:['x.x.x.x.x.x.x.x.']},
 A:sec('Am|Bb|Am|G|Am|Bb|E7|Am',"a a e' a c'2 a2|a# a# f' d' a#4|a c' e' c' a2 e2|g b d' b g4|e' e' a' e' c'2 e'2|f' d' a# d' f'2 d'2|e' d' b g# b2 d'2|a4 .4"),
 B:sec('F|G|Am|Am|Dm|Am|E7|E7',"c'3 f' a'2 f'2|d'3 g' b'2 g'2|a'2 e'2 c'2 e'2|a4 .4|f' f' d' a d'2 f'2|e' e' c' a c'2 e'2|g#' b' g#' e' b2 e'2|g#'4 .4")};
/* 反攻、Dave 的城堡：轮到我们敲门 */
SG.ga_atk={g:-6.6,key:0,o:-12,b:[116,132,144],ld:['brass','voc','brass','whis'],cp:['organ','x..x..x.x..x..x.','x.xx..x.x.xx.xx.'],bs:['bass','R...R...5...5...','R.RRR.RR5.555.a.'],b2:'syn',ar:'harp',pd:'brass',dr:{K:['x...x...x...x...'],s:['x.xx..x.x.xx.xxx','..x...x...x..xxx'],T:['x.......x.......','x..x..x.x..x..xx'],C:['x...............']},
 A:sec('C|C|F|G|Am|F|G|C',"g g c' c' e'2 c'2|g g c' e' g'4|a' f' c' a c'2 f'2|g' d' b g b2 d'2|e' e' e' d' c'2 a2|f' f' f' e' c'2 a2|g b d' f' e' d' b g|c'4 .4"),
 B:sec('F|C|G|Am|F|C|D7|G',"f'4 a'2 f'2|e'4 g'2 e'2|d' g' b' g' d'2 b2|c'2 e'2 a'4|a' a' g' f' c'2 f'2|g' g' f' e' c'2 e'2|f#' a' d' f#' a'2 d'2|g'4 .4")};
SG.ga_r6={...SG.ga_atk,key:-3,ld:['lead','brass','chip','voc'],b:[118,136,148],g:-6.8};
/* 夜袭：蹑手蹑脚 */
SG.ga_night={g:-5.6,key:-5,b:[84,108,124],sw:.1,ld:['vib','flute','pizz','str'],cp:['pizz','1.....2.....3...','x.....x..x....x.'],bs:['up','R.......a.......','R..R....5..a....'],b2:'syn',ar:'box',pd:'pad',dr:{k:['x...............','x.....x.x.......'],r:['....x.......x..x'],S:['..o...o...o...o.','x.o.x.o.x.o.x.oo'],T:['..............oo'],h:['....o.......o...']},
 A:sec('Am|E7|Am|F|Dm|Am|B7|E7',"a4 e2 c'2|b3 g# e4|c' b a e a4|f2 a2 c'4|d'3 c' a2 f2|c'3 b a2 e2|d#2 f#2 b2 a2|g#6 .2"),
 B:sec('F|E7|Am|Am|Dm|E7|Am|E7',"c' a f a c'2 f'2|b g# e g# b2 e'2|a c' e' a' e'2 c'2|a6 .2|f' d' a d' f'4|e' b g# b e'4|c'2 b2 a4|b4 g#4")};
/* 小队长 */
SG.ga_mini={g:-6,key:-1,o:-12,b:[120,136,146],ld:['brass','organ','str'],cp:['str','x.x.x.x.x.x.x.x.','x.xxx.xxx.xxx.xx'],bs:['syn','R.R.R.R.R.R.5.a.','R.RRR.RRR.RR5.a.'],b2:'syn',ar:'box',pd:'str',dr:{K:['x...x...x...x...'],s:['....x.......x.oo'],T:['x..x..x...x.....'],h:['x.o.x.o.x.o.x.oo']},
 A:sec('Am|F|Dm|E7|Am|F|Dm|E7',"a a c' a e'2 c'2|f f a f c'2 a2|d' f' d' a f2 d'2|e' d' b g# b4|a' g' e' c' a2 e'2|f' e' c' a f2 c'2|d' f' a' f' d'2 a2|b2 g#2 e4"),
 B:sec('C|G|Am|E7|C|G|F|E7',"e' g' e' c' g2 c'2|d' g' d' b g4|c' e' a' e' c'2 a2|b e' g#' e' b4|g'2 e'2 c'2 e'2|g'2 d'2 b2 d'2|a'2 f'2 c'2 f'2|g#'4 b'4")};
/* 大王登场 */
SG.ga_boss={g:-6,key:-2,o:-12,b:[126,142,152],ld:['brass','voc','str','organ','brass'],cp:['brass','x.....x...x.....','x..x..x...x..xx.'],bs:['syn','R.RRR.RRR.RRR.a.','RRRRRRRRRRRR5.a.'],b2:'syn',ar:'harp',pd:'voc',dr:{K:['x..x..x.x..x..x.','x.xx..x.x.xx.xx.'],s:['....x.......x..x','....x..o....x.xx'],T:['x...x...x...x.xx'],C:['x...............'],h:['xxxxxxxxxxxxxxxx']},
 A:sec('Am|Bb|Am|E7|F|G|Am|E7',"a'2 e' a' c'' b' a'2|f'2 d' f' a#'2 f'2|e' a' e' c' a2 c'2|e' g#' b' g#' e'4|f' a' f' c' a2 f'2|g' b' g' d' b2 g'2|a'2 e'2 c'2 a2|b4 e'4".replace("c''","b'")),
 B:sec('F|Em|Dm|Am|F|Em|B7|E7',"a'4 f'2 c'2|g'4 e'2 b2|f'4 d'2 a2|e'2 c'2 a4|a' f' c' f' a'2 c'2|g' e' b e' g'2 b2|f#'2 d#'2 b2 a2|g#2 b2 e'4"),
 C:sec('Dm|Am|E7|Am|Dm|Am|E7|E7',"d' a f a d'2 f'2|c' a e a c'2 e'2|b g# e g# b2 d'2|a2 c'2 e'4|f'2 a'2 f'2 d'2|e'2 a'2 e'2 c'2|e' g#' b' g#' e' b g# e|e'4 .4")};
/* 无尽和每日 */
SG.ga_end={g:-6.6,key:3,o:-12,b:[112,130,146],ld:['lead','brass','chip','str'],cp:['ep','x..x..x..x..x.x.','x.x.xx.x.x.xx.x.'],bs:['syn','R.R.R.R.R.R.R.R.','R.R8R.R.5.58R.a.'],b2:'syn',ar:'chip',pd:'pad',dr:{K:['x...x...x...x...','x...x..xx...x.x.'],c:['....x.......x...'],h:['x.xxx.xxx.xxx.xx'],o:['..x...x...x...x.'],T:['..............xx']},
 A:sec('Am|C|G|F|Am|C|G|E7',"e' e' a e' d'2 c'2|e' g' e' c' g4|d' d' g d' c' b g2|a c' f' c' a4|a' a' e' a' g'2 e'2|g' e' c' e' g'4|b' g' d' g' b'2 d'2|g#'4 e'4"),
 B:sec('F|G|Am|C|F|G|Am|E7',"c' f' a' f' c'2 a2|d' g' b' g' d'2 b2|e'3 c' a2 c'2|g'3 e' c'4|a'2 g' f' c'2 f'2|b'2 a' g' d'2 g'2|a' e' c' e' a'4|g#'2 b'2 e'4")};
SG.ga_day={g:-6.6,key:-1,b:[108,126,140],sw:.06,ld:['chip','mar','whis','brass'],cp:['piano','x..x..x...x.x...','x.x..x.x..x.x.x.'],bs:['bass','R...5...8...5...','R.5.8.5.R.5.8.a.'],b2:'syn',ar:'mar',pd:'organ',dr:{k:['x...x...x...x...','x..xx...x..xx...'],c:['....x.......x...'],S:['x.xxx.xxx.xxx.xx'],w:['x.....x.....x...'],s:['......o......oo.']},
 A:sec('C|Am|F|G|C|Am|F G|C',"c' e' g' e' c' g c'2|a c' e' c' a4|f' c' a c' f'2 a'2|g' d' b d' g'4|e' g' e' c' g2 e'2|c' e' a' e' c'2 a2|a c' f' c' b d' g' d'|c'4 .4"),
 B:sec('F|C|Dm|Am|F|C|D7|G',"a' f' a' c' f'4|g' e' g' c' e'4|f' d' f' a d'4|e' c' e' a c'4|a a c' f' a'2 f'2|g g c' e' g'2 e'2|f#' d' a d' f#'2 a'2|g'4 .4")};
/* 赢 */
SG.ga_win={g:-6,key:0,b:[116,122,126],ld:['brass','whis','brass'],cp:['str','x..xx.x.x..xx.x.','x.x.xx.xx.x.xx.x'],bs:['bass','R...5...R...5.a.','R.5.8.5.R.5.8.a.'],ar:'bell',pd:'str',dr:{K:['x...x...x...x...'],s:['x.xxx.x.x.xxx.xx'],C:['x...............'],t:['x...x...x...x...']},
 A:sec('C|F|C|G|C|F|G|C',"c' c' c' g e'2 c'2|f' f' f' c' a'4|g' e' c' e' g'2 e'2|d'6 .2|g' g' e' c' e'2 g'2|a' a' f' c' f'2 a'2|g' f' d' b g b d'2|c'4 .4"),
 B:sec('Am|Em|F|C|F|C|D7|G',"a' e' a' c' e'2 a2|g' e' g' b e'4|f'2 a'2 f'2 c'2|e'2 g'2 c'4|a'3 g' f' e' c'2|g'3 f' e' c' g2|f#'2 a'2 d'2 f#'2|g'4 .4")};
/* 输：坐在地上喘口气 */
SG.ga_lose={g:-4,key:-3,b:[76,80,84],ld:['flute','piano','str'],cp:['harp','1.2.3.2.1.2.3.2.','1.3.2.3.4.3.2.3.'],bs:['up','R.......5.......','R.....5.R.......'],ar:'vib',pd:'str',dr:{T:['x.......o.......'],S:['o...o...o...o...']},
 A:sec('Am|F|C|G|Am|F|Dm|E7',"e'3 c' a4|c'3 a f4|e2 g2 c'3 b|d'6 .2|a'3 e' c'4|a'3 f' c'4|f'2 e'2 d'2 a2|g#4 b4"),
 B:sec('F|C|G|Am|F|C|G|C',"a2 c'2 f'4|g2 c'2 e'4|b2 d'2 g'3 f'|e'6 .2|f'2 e' d' c'2 a2|e'2 d' c' g4|d'3 c' b2 d'2|c'6 .2")};
})();
