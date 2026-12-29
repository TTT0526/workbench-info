// 整个 App 一个离线缓存。改了内容就把 mkapp.py 里的 VER 加一。
const V='gary-app-v__V__',CORE=__CORE__,REST=__REST__;
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('gary-app-v')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
let busy=0;self.addEventListener('message',e=>{if(e.data!=='rest'||busy)return;busy=1;e.waitUntil((async()=>{const c=await caches.open(V);for(const f of REST)if(!await c.match(f))try{await c.add(f)}catch(x){}busy=0})())});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.location.origin))return;e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put(e.request,c))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||(e.request.mode==='navigate'?caches.match('./'):Response.error()))))});
