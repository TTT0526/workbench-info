// 第一次打开时把整个游戏存进手机，之后没有网络也能玩。改了游戏就把版本号加一。
const V='gary-run-v67',FILES=['./','index.html','acct.js','music.js','how.js','face.jpg','three.module.min.js','GLTFLoader.js','BufferGeometryUtils.js','gary.glb','dave.glb','granny.glb','ballball.glb','xiaoliu.glb','cat.glb','penguin.glb','manifest.json','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('gary-run-v')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.location.origin))return;e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))))});
