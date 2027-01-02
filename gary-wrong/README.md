# Gary 又错了（试玩版：给花浇水）
手机直屏网页，单独一个文件夹，没有碰现在上线的版本。用任何静态服务器打开 `index.html`。

- `tasks/water.js`：一个任务一个档案：东西、放哪里、身上带什么会怎样、哪个是对的。加任务就照着写一个。
- `outcomes/`：每一种倒霉一个档案（动作、镜头、声音、Gary 的那句话）。
- `game.js` 规则、走路、录影倒带；`main.js` 画面、手指、开场；`world.js` 房子和院子；`items.js` 东西。
- `gary.js` 用的是游戏里正版 Gary（`dev/bake_*.py` 从 `app-src/glb/gary.glb` 取出来）。
- `music.js` 每个地方放哪首，一行一个；`voice.js` 代码做的人声，`VOICE_FILES` 填真录音就会换掉；`sounds.js` 音效。
- 改了画面上的字，跑一次 `python3 dev/mkfont.py`。网址加 `?test=1` 就由测试程序推进时间。

音乐：Silly Intro — Alexander Nakarada（creatorchords.com）CC BY 4.0；Unused Shop Loop — Steven O'Brien（steven-obrien.net）；The Builder — Kevin MacLeod（incompetech.com）CC BY 4.0。
