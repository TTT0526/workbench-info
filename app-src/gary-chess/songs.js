/* 自走棋的曲子：首页、备战（前期、后期）、开打三首、野怪大王、只剩两人、赢、输、站位课。旋律都是自己写的 */
(()=>{const G=window.GM;if(!G)return;const{SG,sec}=G;
/* 首页：金杯在台上等人来拿，慢慢的宫廷舞曲 */
SG.ch_home={g:-4.4,key:5,o:-12,b:[92,96,100],sw:.06,ld:['harp','flute','box','str'],cp:['harp','1.3.2.3.1.3.2.4.','1.2.3.4.3.2.3.2.'],bs:['up','R.....5.R...5...','R...5...8...5...'],ar:'bell',pd:'str',dr:{t:['x...o...x...o...'],S:['..o...o...o...oo'],k:['x.......o.......'],T:['............o.o.']},
 A:sec('C|F|C|G|Am|F|Dm G|C',"g3 e c'2 g2|a2 c'2 f'3 e'|e' d' c' g e'4|d'6 .2|c'3 b a2 e'2|f'2 e' c' a4|f a d' c' b g a b|c'6 .2"),
 B:sec('Am|Em|F|C|F|Em|Dm|G',"e'2 e' d' c'2 a2|b3 a g4|a c' f'2 e'2 c'2|g6 .2|a2 a b c'2 f'2|g'2 e' d' b4|a2 d'2 f'2 a'2|g'4 d'4")};
/* 备战（前期）：摸着下巴想，拨弦和木琴 */
SG.ch_prep={g:-5.4,key:0,b:[96,108,112],sw:.12,ld:['mar','pizz','vib','flute'],cp:['pizz','x...x..x..x.x...','1.2.3...2.1.3...'],bs:['up','R.......5...R...','R..R....5..5..a.'],ar:'vib',pd:'pad',dr:{r:['x..x..x...x.x...'],S:['x.o.x.o.x.o.x.oo'],k:['x.......x..o....'],w:['......x.......x.']},
 A:sec('C|Am|Dm|G|C|Am|F G|C',"c e g2 . e g2|a g e c e4|d f a2 . f a2|b a g d g4|g c' b c' g2 e2|a c' b a e2 c2|f a c' a g b d' b|c'4 .4"),
 B:sec('F|C|Dm|Am|F|C|D7|G',"a2 . c' a f c2|g2 . c' g e c2|f2 . a f d a,2|e6 .2|a c' f' c' a2 f2|g c' e' c' g2 e2|f# a d' a c' a f# d|g4 b4")};
/* 备战（后期）：人越来越少，低音开始走 */
SG.ch_prep2={g:-5.8,key:-3,b:[92,106,112],ld:['ep','str','gtr','vib'],cp:['ep','x.....x...x.....','..x..x....x..x..'],bs:['bass','R...R...5...R...','R..R..5.R..R..a.'],ar:'pizz',pd:'str',dr:{k:['x.....x.x.......','x..x....x.x.....'],s:['....o.......o...'],h:['x.x.x.x.x.x.x.xx'],T:['..............oo']},
 A:sec('Am|Am|F|G|Am|C|Dm|E7',"a2 . e a2 b2|c'3 b a4|a2 . f a2 c'2|b3 a g4|e'2 . c' a2 e'2|d' c' g2 e4|f2 a2 d'2 f'2|e'3 d' b4"),
 B:sec('F|G|Em|Am|F|G|E7|E7',"c'2 f'3 e' c'2|d'2 g'3 f' d'2|b e' b g b2 e'2|c'6 .2|a c' e' f' e'2 c'2|b d' f' g' f'2 d'2|e' d' b g# b2 e'2|g#'4 .4")};
/* 开打一：号角对鼓，正面冲 */
SG.ch_f1={g:-6.4,key:2,o:-12,b:[124,138,148],ld:['brass','str','whis','brass'],cp:['str','x..x..x.x..x..x.','x.xx..x.x.xx..x.'],bs:['bass','R.R.R.R.5.5.R.R.','R.RRR.R.5.55R.a.'],b2:'syn',ar:'harp',pd:'organ',dr:{K:['x...x...x...x...'],s:['....x.......x..o','....x..o....x.oo'],h:['x.x.x.x.x.x.x.x.'],T:['x.......x...x.x.']},
 A:sec('Am|G|F|G|Am|C|F G|Am',"a2 a b c'2 a2|b2 g d g2 b2|c'2 c' d' c'2 a2|d'3 b g4|e'2 e' d' c'2 e'2|g'2 e' c' g2 c'2|a c' f' c' b d' g' d'|a'4 .4"),
 B:sec('F|G|Am|C|F|G|E7|E7',"f'3 e' c' a c' e'|g'3 f' d' b d' f'|e'2 c'2 a2 e'2|g'6 .2|a'2 f' c' a2 c'2|b'2 g' d' b2 d'2|g#'2 e'2 b2 e'2|g#' a' b' g#' e'4"),
 C:sec('Dm|Am|Dm|Am|F|C|G|E7',"d'2 a2 f'4|e'2 c'2 a4|d' e' f' d' a2 d'2|c' d' e' c' a4|c'2 f'2 a'2 g'2|e'2 c'2 g4|b2 d'2 g'2 f'2|e'4 g#'4")};
/* 开打二：又跳又闹，动物打群架 */
SG.ch_f2={g:-6.6,key:-2,b:[122,140,150],sw:.08,ld:['chip','mar','brass','steel'],cp:['piano','..x...x...x...x.','x..x..x...x.x.x.'],bs:['bass','R...5...8...5...','R.8.5.8.R.8.5.a.'],ar:'mar',pd:'organ',dr:{k:['x...x...x...x...','x..xx...x..xx...'],c:['....x.......x...'],S:['xoxxxoxxxoxxxoxx'],H:['..o..o....o..o..'],w:['x.....x.....x...']},
 A:sec('C|C|F|G|C|C|Dm G|C',"c' . c' g a g e g|c' . c' d' e'2 c'2|a . a c' f' c' a c'|d' . d' b g4|e' . e' c' g c' e' g'|g' f' e' d' c'2 g2|f a d' f' g d' b g|c'2 e'2 c'4"),
 B:sec('Am|F|C|G|Am|F|D7|G',"a c' e' c' a2 e'2|f' e' c' a f4|g c' e' g' e' c' g2|b d' g' d' b4|c' c' . b a a . e'|f' f' . e' c' c' . a|f# a c' d' f#' d' c' a|g2 b2 d'4")};
/* 开打三：摇滚风琴，场地晚了灯都亮了 */
SG.ch_f3={g:-6.8,key:-5,o:-12,b:[120,134,146],ld:['lead','organ','lead','voc'],cp:['organ','x..x..x..x..x...','x.x..x.x..x.x...'],bs:['syn','R.R.R.R.R.R.5.a.','RRR.RRR.RRR.5.a.'],b2:'syn',ar:'chip',pd:'pad',dr:{K:['x..x..x.x..x....','x..x..x.x.xx....'],s:['....x.......x...','....x..o....x.xo'],h:['xxxxxxxxxxxxxxxx'],C:['x...............']},
 A:sec('Am|F|G|Em|Am|F|G|Am',"a a c' a e'2 d'2|c'3 a f2 a2|b b d' b g2 d'2|e'3 b g4|a c' e' a' g'2 e'2|f'2 e' c' a2 c'2|d' b g b d' e' g' b'|a'4 .4"),
 B:sec('F|C|G|Am|F|C|E7|E7',"c'4 a'3 g'|e'4 g'4|d'3 e' d' b g b|c'4 e'4|f' g' a'2 f'2 c'2|g' e' c'2 g4|b e' g#' e' b' g#' e' b|e'4 .4")};
/* 野怪大王：地板在震 */
SG.ch_boss={g:-6,key:-4,b:[112,126,136],ld:['brass','organ','brass','str'],cp:['str','x...x...x...x.x.','x..x..xxx..x..xx'],bs:['syn','R...R...R...R.a.','R..R..R.R..R.5a.'],b2:'syn',ar:'box',pd:'brass',dr:{T:['x..x..x.x..x..xx','x.xx..x.x.xx.xxx'],K:['x.......x.......'],s:['............x...','....x.......x.xx'],t:['x...x...x...x...']},
 A:sec('Am|Am|Bb|Am|Dm|Am|Bb|E7',"a,2 c2 e2 a2|g#2 a2 e4|a#2 a f d2 f2|e6 .2|d2 f2 a2 d'2|c'3 b a4|d' c' a# a f2 a#2|b2 g#2 e4"),
 B:sec('F|G|Am|Am|Bb|Bb|E7|E7',"f a c' f' c'2 a2|g b d' g' d'2 b2|a c' e' a' e'2 c'2|a'4 e'4|a#2 d' f' d'2 a#2|f'2 d' a# f4|e g# b d' b2 g#2|e'4 b4")};
/* 只剩两人：心跳、弦乐、全场屏住呼吸 */
SG.ch_final={g:-6.8,key:1,o:-12,b:[116,142,154],ld:['str','voc','brass','str','lead'],cp:['piano','x.x.x.x.x.x.x.x.','x.xxx.xxx.xxx.xx'],bs:['syn','R.......R.......','R.RRR.RRR.RRR.a.'],b2:'syn',ar:'harp',pd:'voc',dr:{K:['x.x.....x.x.....','x...x...x...x.x.'],T:['..............xx','x..x..x.x..x..xx'],s:['............o...','....x.......x..x'],h:['..x...x...x...x.']},
 A:sec('Am|F|C|G|Dm|Am|F|E7',"e'4 a'4|g'2 f'2 c'4|e'3 d' c'2 g2|d'6 .2|f'4 d'2 a'2|e'3 c' a4|f' e' c' a f'2 a'2|g#'4 e'4"),
 B:sec('Am|G|F|E7|Am|G|F|E7',"a c' e' a' e' c' a e'|g b d' g' d' b g d'|f a c' f' c' a f c'|e g# b e' g#' e' b g#|a'2 e'2 c'2 e'2|g'2 d'2 b2 d'2|f'2 c'2 a2 c'2|e'2 g#'2 b'4"),
 C:sec('F|G|Am|Am|F|G|A|A',"c'4 f'2 a'2|b4 d'2 g'2|c'4 e'2 a'2|e'6 .2|a'4 g'2 f'2|b'4 a'2 g'2|a'4 e'4|c#'4 e'4")};
/* 第一名：抱着金杯绕场 */
SG.ch_win={g:-6.2,key:2,b:[118,124,128],ld:['brass','whis','brass','steel'],cp:['uke','x..xx.x.x..xx.x.','x.xx.xx.x.xx.xx.'],bs:['bass','R...5...R...5.a.','R.5.8.5.R.5.8.a.'],ar:'bell',pd:'str',dr:{K:['x...x...x...x...'],c:['....x.......x...'],S:['x.xxx.xxx.xxx.xx'],C:['x...............'],H:['......o.......oo']},
 A:sec('C|F|G|C|F|C|G|C',"g c' c' e' g'4|f' a' f' c' a4|g b d' g' f' d' b2|e'4 c'4|a c' f' a' f'2 c'2|g c' e' g' e'2 c'2|b d' g' f' e' d' b d'|c'4 .4"),
 B:sec('Am|Em|F|C|Am|Em|F|G',"e'2 e' c' a2 c'2|b2 b g e4|a c' f' e' c'2 a2|g2 c'2 e'4|a'2 g' e' c'2 e'2|g'2 e' b g4|f' f' e' c' a c' f' a'|g'4 d'4")};
/* 没拿到第一：拍拍肩膀，下一局再来 */
SG.ch_lose={g:-3.6,key:-3,b:[80,84,88],ld:['piano','flute','harp'],cp:['harp','1.2.3.2.4.2.3.2.','1.3.2.3.4.3.2.3.'],bs:['up','R.......5.......','R.....5.R.......'],ar:'vib',pd:'str',dr:{S:['x...o...x...o...'],k:['x.......o.......']},
 A:sec('C|G|Am|Em|F|C|Dm|G',"e'3 d' c'2 g2|b2 d'2 g4|c'3 b a2 e2|g6 .2|a2 c'2 f'3 e'|e'2 c'2 g4|f2 a2 d'2 c'2|b4 d'4"),
 B:sec('F|G|C|Am|F|G|C|C',"a c' f'2 e'2 c'2|b d' g'2 f'2 d'2|e'3 d' c'4|a4 e'4|f'2 e' d' c'2 a2|d'2 c' b a2 b2|c'6 .2|.8")};
/* 站位课：老师在黑板前面 */
SG.ch_class={g:-5.2,key:7,o:-12,b:[100,106,110],sw:.1,ld:['whis','uke','mar'],cp:['uke','x...x.x.x...x.x.','x..x..x.x..x..x.'],bs:['up','R.......5.......','R...5...R...5...'],ar:'mar',pd:'pad',dr:{r:['x...x...x...x.x.'],S:['..x...x...x...x.'],k:['x.......x.......']},
 A:sec('C|G|C|F|C|Am|Dm|G',"c' g e g c'4|b g d g b4|c' g e g c' d' e'2|f'2 c'2 a4|e' . d' c' g2 e2|a . b c' e'2 c'2|d' c' a f a2 d'2|b4 g4"),
 B:sec('F|C|G|C|F|C|D7|G',"a a c' a f2 a2|g g c' g e2 g2|b d' b g d2 g2|e' c' g e c4|f a c' f' e'2 c'2|g c' e' g' e'2 c'2|f#' d' a f# d2 a2|g4 .4")};
})();
