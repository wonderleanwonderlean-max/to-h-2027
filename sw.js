// 打开过一次后，断网也能再打开。优先用网络上的新版本，3 秒没回应就用缓存。
const CACHE='h2027-v3',ROOT=new URL('./',self.location).href,FONT=ROOT+'serif.woff',LETTER=ROOT+'letter.html';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(c=>c.addAll([ROOT,FONT,LETTER])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('h2027-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  const u=new URL(e.request.url);u.search='';u.hash='';
  const key=u.href===ROOT||u.href===ROOT+'index.html'?ROOT:u.href===FONT?FONT:u.href===LETTER?LETTER:null;
  if(!key)return;
  const net=fetch(e.request).then(async r=>{if(r.ok){const c=await caches.open(CACHE);await c.put(key,r.clone())}return r});
  e.waitUntil(net.catch(()=>{}));
  e.respondWith((async()=>{
    const hit=await caches.match(key);
    if(!hit)return net;
    if(key===FONT)return hit;
    return Promise.race([net.catch(()=>hit),new Promise(res=>setTimeout(()=>res(hit),3000))]);
  })());
});
