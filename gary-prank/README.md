# Gary 的世界：整蛊玩法试玩版

手机直着拿、一根拇指玩的一小局：溜进 Gary 家，动手脚，顶着橘子溜出去。打开 `index.html` 就能玩（要放在网页服务器上，直接双击不行）。不用连网、没有账号。它不在正式版里，`mkapp.py` 也不会打包它。

| 档案 | 管什么 |
|---|---|
| `gary.js` | Q 版 Gary 的样子。整个人由一组数字决定，回放就是把数字再放一次 |
| `anim.js` | 走、跑、顶东西、爬梯、坐、发呆等动作 |
| `house.js` | 两层剖面屋和外面的院子 |
| `props/` | 每个整人道具一个档案：样子、声音、什么时候中招、Gary 的反应 |
| `sim.js` | 一局的规则：小偷、头顶的橘子、屋主 Gary 的生活、看见、追、抓 |
| `fx.js` `snd.js` `light.js` `kit.js` | 特效、声音、灯光、共用工具 |
| `main.js` | 镜头、按键、提示、回放、结算 |
| `dev/` | 看动作用的页面、做字体的脚本 |

加新道具：照着 `props/` 里任何一个写一个新档案，加进 `props/index.js` 那一行，规则不用改。任何一段戏都能单独点名来演：`S.perform('chili',{x:.38,y:0,rig:['soda']})`。

`font.woff2` 是从 ZCOOL KuaiLe（SIL Open Font License）挑字做的；改了画面文字要跑 `dev/mkfont.py`。three.js 是 MIT 授权。
