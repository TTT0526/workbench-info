// 第一次打开时把整个游戏存进手机，之后没有网络也能玩。改了游戏就把版本号加一。
const V='gary-chess-v1',FILES=['./','index.html','../gary/acct.js','manifest.json','../gary/three.module.min.js','../gary/GLTFLoader.js','../gary/BufferGeometryUtils.js','../gary/gary.glb','../gary/dave.glb','../gary/granny.glb','../gary/cat.glb','../gary/penguin.glb','../gary/ballball.glb','../gary/xiaoliu.glb','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('gary-chess-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))))});
