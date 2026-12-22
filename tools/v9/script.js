// ===== V9: 花瓣狮子、水晶球、火漆信封、插画签卡、山坡上的两只狮子 =====
(()=>{'use strict';const $=id=>document.getElementById(id),RM=matchMedia('(prefers-reduced-motion: reduce)'),TAU=Math.PI*2,rnd=(a,b)=>a+Math.random()*(b-a);
const vib=p=>{try{if(navigator.userActivation?.hasBeenActive!==false)navigator.vibrate?.(p)}catch{}};
const letter=$('letter'),night=$('night');
// sky follows the page
const sync=()=>{const st=['intro','tune','letter'].find(id=>$(id).classList.contains('active'));if(st&&document.body.dataset.stage!==st)document.body.dataset.stage=st};
['intro','tune','letter'].forEach(id=>new MutationObserver(sync).observe($(id),{attributes:true,attributeFilter:['class']}));sync();
// ---- snow globe ----
const globe=$('globe'),cv=$('snow'),x=cv.getContext('2d'),lion=globe.querySelector('.lion'),say=$('say');let R=100,fl=[],raf=0,last=0,wx=0,wy=0,spin=0,calm=0;
const COL=['#fff','#fff','#ffe9f0','#fff4dc'],PET=['#ff9fb4','#ffc4cd','#ffd9dc'];
const mk=k=>({x:rnd(-.8,.8),y:rnd(-.8,.6),vx:0,vy:0,r:k==='p'?rnd(3,5):k==='s'?rnd(1.6,3):rnd(.8,2.2),k,c:(k==='p'?PET:COL)[(Math.random()*(k==='p'?3:4))|0],a:rnd(0,TAU),w:rnd(-2,2),t:rnd(.045,.11)});
function size(){const s=cv.clientWidth,d=Math.min(2,devicePixelRatio||1);if(!s)return false;R=s/2;cv.width=cv.height=Math.round(s*d);x.setTransform(d,0,0,d,R*d,R*d);return true}
for(let i=0;i<74;i++)fl.push(mk(i%9===0?'s':'n'));
function draw(){x.clearRect(-R,-R,R*2,R*2);for(const f of fl){const px=f.x*R,py=f.y*R;x.fillStyle=f.c;if(f.k==='n'){x.globalAlpha=.9;x.beginPath();x.arc(px,py,f.r,0,TAU);x.fill()}else if(f.k==='s'){x.globalAlpha=.5+.5*Math.sin(f.a*3);const q=f.r*1.9;x.beginPath();for(let k=0;k<8;k++){const A=k*TAU/8,m=k%2?q*.28:q;x.lineTo(px+Math.cos(A)*m,py+Math.sin(A)*m)}x.fill()}else{x.globalAlpha=.95;x.save();x.translate(px,py);x.rotate(f.a);x.beginPath();x.ellipse(0,0,f.r,f.r*.55,0,0,TAU);x.fill();x.restore()}}x.globalAlpha=1}
function step(now){raf=0;if(document.hidden||document.body.dataset.stage!=='intro'){last=0;return}const dt=last?Math.min(.04,(now-last)/1000):.016;last=now;wx*=Math.exp(-2.2*dt);wy*=Math.exp(-2.6*dt);spin*=Math.exp(-.9*dt);
for(const f of fl){f.a+=f.w*dt;const g=f.t*(f.k==='p'?.8:1);f.vx+=(wx+(-f.y*spin)+Math.sin(now/900+f.a)*.04-f.vx)*Math.min(1,3*dt);f.vy+=(g+wy+f.x*spin-f.vy)*Math.min(1,3*dt);f.x+=f.vx*dt;f.y+=f.vy*dt;const d=Math.hypot(f.x,f.y);if(d>.95){f.x*=.95/d;f.y*=.95/d;f.vx*=.5;f.vy*=.5}if(f.y>.66+f.x*f.x*.1&&Math.abs(spin)<.25){f.y=.66+f.x*f.x*.1;f.vx*=.8;f.rest=(f.rest||0)+dt;if(f.rest>rnd(3,9)){if(f.k==='p'){f.gone=1}else{f.x=rnd(-.7,.7);f.y=-Math.sqrt(.86-f.x*f.x);f.rest=0}}}}
fl=fl.filter(f=>!f.gone);draw();raf=requestAnimationFrame(step)}
const go=()=>{if(!raf&&!document.hidden){if(!cv.width||cv.width===300)size();if(RM.matches){draw();return}raf=requestAnimationFrame(step)}};
function shake(p=1){spin=clampA(spin+(Math.random()<.5?-1:1)*2.6*p,4.2);wy-=1.1*p;for(const f of fl){f.vx+=rnd(-1.3,1.3)*p;f.vy-=rnd(.3,1.7)*p;f.rest=0}go()}
const clampA=(v,m)=>Math.max(-m,Math.min(m,v));
const LINES=['嗷～','（抖了抖花瓣）','再摇一下嘛','它在等你，开启序章'];let taps=0,sayT=0,joyT=0;
function poke(){shake(1);lion.classList.add('joy');clearTimeout(joyT);joyT=setTimeout(()=>lion.classList.remove('joy'),1900);if(fl.length<120)for(let i=0;i<7;i++){const f=mk('p');f.x=rnd(-.25,.25);f.y=rnd(-.2,.1);f.vx=rnd(-1.4,1.4);f.vy=rnd(-1.8,-.3);fl.push(f)}say.textContent=LINES[Math.min(taps++,99)%LINES.length];say.classList.add('on');clearTimeout(sayT);sayT=setTimeout(()=>say.classList.remove('on'),1700);vib([8,40,12])}
const coil=document.querySelector('.coil');let gd=null,moved=0;
coil.addEventListener('pointerdown',e=>{gd={x:e.clientX,y:e.clientY,t:e.timeStamp};moved=0});coil.addEventListener('pointermove',e=>{if(!gd&&e.pointerType!=='mouse')return;const q=gd||{x:e.clientX-(e.movementX||0),y:e.clientY-(e.movementY||0)},dx=e.clientX-q.x,dy=e.clientY-q.y;moved+=Math.abs(dx)+Math.abs(dy);wx=clampA(wx+dx/R*1.6,2.4);wy=clampA(wy+dy/R*1.2,2);spin=clampA(spin+dx/R*.9,3.6);if(gd){gd.x=e.clientX;gd.y=e.clientY}});['pointerup','pointercancel','pointerleave'].forEach(k=>coil.addEventListener(k,()=>gd=null));
coil.addEventListener('click',()=>{if(moved<26)poke()});coil.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();poke()}});
if(window.DeviceMotionEvent&&typeof DeviceMotionEvent.requestPermission!=='function'){let lx=0,ly=0,lz=0,lt=0,ready=false;addEventListener('devicemotion',e=>{const a=e.accelerationIncludingGravity;if(!a||a.x==null||document.body.dataset.stage!=='intro'||RM.matches)return;const d=Math.abs(a.x-lx)+Math.abs(a.y-ly)+Math.abs(a.z-lz);lx=a.x;ly=a.y;lz=a.z;if(!ready){ready=true;return}const now=performance.now();if(d>17&&now-lt>260){lt=now;shake(Math.min(1.5,d/22));lion.classList.add('joy');clearTimeout(joyT);joyT=setTimeout(()=>lion.classList.remove('joy'),1700)}},{passive:true})}
new MutationObserver(()=>{if(document.body.dataset.stage==='intro')go()}).observe(document.body,{attributes:true,attributeFilter:['data-stage']});document.addEventListener('visibilitychange',()=>{last=0;go()});addEventListener('resize',()=>{if(cv.clientWidth&&Math.abs(cv.clientWidth/2-R)>.5){size();draw()}},{passive:true});size();go();
// ---- envelope ----
let envDone=['letter','night','confide','bouquet','done'].includes(window.__prog?.at);const seal=$('envSeal'),tiltEl=$('tilt');
function sealUp(){letter.classList.remove('crack','opened','rise','settle','reveal');letter.classList.add('has-env','sealed');tiltEl.inert=true}
function openEnv(){if(!letter.classList.contains('sealed')||letter.classList.contains('crack'))return;envDone=true;vib([12,30,24]);const add=(c,ms)=>setTimeout(()=>letter.classList.add(c),RM.matches?0:ms);letter.classList.add('crack');add('opened',420);add('rise',1000);add('settle',2150);setTimeout(()=>{letter.classList.remove('has-env','sealed','crack','opened','rise','settle');letter.classList.add('reveal');tiltEl.inert=false;$('pcb').focus({preventScroll:true})},RM.matches?0:3050)}
seal.addEventListener('click',e=>{e.stopPropagation();openEnv()});$('wrap').addEventListener('click',e=>{if(letter.classList.contains('sealed')){e.stopPropagation();openEnv()}},true);
if(!envDone)sealUp();$('replay').addEventListener('click',()=>setTimeout(sealUp,700));
// ---- fortune cards ----
const art=$('lotArt'),shelf=$('lotShelf'),NAMES=['胃安','猪猪','狮子','安康','缘分'];shelf.innerHTML=NAMES.map((_,i)=>`<i><svg viewBox="0 0 120 120"><use href="#lotA${i}"/></svg></i>`).join('');
new MutationObserver(()=>{const i=NAMES.indexOf($('lotTitle').textContent);if(i<0)return;if(!$('lot').hidden)art.setAttribute('href','#lotA'+i);else if($('wishmsg').textContent)shelf.children[i].classList.add('got')}).observe($('lot'),{attributes:true,attributeFilter:['hidden']});$('replay').addEventListener('click',()=>[...shelf.children].forEach(c=>c.classList.remove('got')));
// ---- the hill ----
const watch=$('watch'),panel=document.querySelector('.night-bottom');const fitPanel=()=>{if(panel.offsetHeight)night.style.setProperty('--panel',panel.offsetHeight+Math.max(16,parseFloat(getComputedStyle(night).paddingBottom)||16)+'px')};
if(window.ResizeObserver)new ResizeObserver(fitPanel).observe(panel);
let twoT=0;new MutationObserver(()=>{const fin=night.classList.contains('finale');if(fin&&!twoT&&!watch.classList.contains('two'))twoT=setTimeout(()=>{twoT=0;if(night.classList.contains('finale'))watch.classList.add('two')},RM.matches?0:3600);if(!fin){clearTimeout(twoT);twoT=0;watch.classList.remove('two','near')}}).observe(night,{attributes:true,attributeFilter:['class']});
new MutationObserver(()=>{if(!$('nfAfter').hidden)setTimeout(()=>watch.classList.add('two','near'),500)}).observe($('nfAfter'),{attributes:true,attributeFilter:['hidden']});
new MutationObserver(()=>{document.body.dataset.sky=$('modeStars').getAttribute('aria-pressed')==='true'?'stars':'fire';fitPanel()}).observe($('modeStars'),{attributes:true,attributeFilter:['aria-pressed']});
})();
