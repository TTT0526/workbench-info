m(){ RNG=$2 timeout 900 node m.js $1 1 1280 720 1.5; }
(T=22 m open 34-352,500-645) &
(m crab 175-240,300-520; m sail 40-125) &
(m vil 0-85; m ice 10-90; m vol 45-130; m jun 20-95; m sky 0-110) &
wait
(K=1.5 timeout 600 node g.js zombie 1 1280 720 22 2.6) & (K=1.5 timeout 600 node g.js ball 1 1280 720 7 2.6) & (K=1.5 timeout 600 node g.js top 1 1280 720 5 2.8) & wait
K=1.5 timeout 600 node g.js run 1 1280 720 12 3
echo 全部录完
