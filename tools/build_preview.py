#!/usr/bin/env python3
"""Build preview/index.html (the 'full version') from the live index.html.
Live page stays untouched; everything new is layered on top here."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / 'index.html').read_text(encoding='utf8')
anime = (ROOT / 'tools' / 'anime-3.2.2.min.js').read_text(encoding='utf8').strip()
s = src

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:100])
    s = s.replace(old, new)

# own progress key, so testing the preview never moves the live card's progress
rep("const K='h2027.at'", "const K='h2027p.at'")
s = s.replace('serif.woff', '../serif.woff').replace("register('sw.js')", "register('../sw.js')")
rep('<title>To 小何 · 2027</title>', '<title>To 小何 · 2027 · 预览</title>')

# ---------------------------------------------------------------- CSS
CSS = r"""
/* ===== V8 preview: UI polish ===== */
.primary{border-radius:28px}
.gate-accept,.finale-open,.night-show,.nf-more,.confide button,.lot button,.night-switch button,.night-controls button,.night-close,#barrage,.primary,.wish,.keep-btn{transition:transform .28s cubic-bezier(.2,.8,.2,1),box-shadow .28s,opacity 1.2s;-webkit-tap-highlight-color:transparent}
.gate-accept:active,.finale-open:active,.night-show:active,.nf-more:active,.confide button:active,.lot button:active,.night-switch button:active,.night-controls button:active,.night-close:active,#barrage:active,.keep-btn:active{transform:scale(.955);transition-duration:.08s}
.kicker{font-size:10px}.tiny{font-size:11px}.footer{font-size:9.5px}.board-label,.board-id{font-size:8.5px}
.lock-msg{min-height:60px}
.night-show{background:linear-gradient(110deg,#f7cbb7d9,#e3c4efd9,#c4d4fcd9)}
.night.playing .night-controls,.night.playing #barrage{opacity:0;pointer-events:none}
.night.finale .night-controls{opacity:.45}
.nf-sub,.nf-note,.nf-after{text-shadow:0 1px 2px #0c0a16,0 0 16px #0c0a16e6}
.night-finale:before{content:"";position:absolute;inset:-40px 0 -20px;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 72% 58% at 50% 36%,#0c0a16a8,transparent)}
.confide{background:radial-gradient(ellipse at 50% 42%,#1d1529f2,#0c0a16fb 72%)}
.shell,.gate,.night{padding-left:max(14px,env(safe-area-inset-left));padding-right:max(14px,env(safe-area-inset-right))}
.shell{padding-left:max(24px,env(safe-area-inset-left));padding-right:max(24px,env(safe-area-inset-right))}
@media(orientation:landscape) and (max-height:500px){.night-brand,.night-title p{display:none}.night-title h2{font-size:44px}.night-bottom{display:grid;grid-template-columns:1fr 1fr;column-gap:10px;max-width:760px;margin:0 auto;width:100%}.night-hint,.night-result{grid-column:1/-1}}
/* ===== two signals: header pair that drifts closer each page ===== */
.pair{position:absolute;right:62px;top:50%;transform:translateY(-62%);display:flex;align-items:center;pointer-events:none}
.pair i{width:6px;height:6px;border-radius:50%;display:block;transition:margin 1.8s cubic-bezier(.45,0,.2,1)}
.pair .p1{background:#ffe7c6;box-shadow:0 0 6px #f2cf98,0 0 14px #f2cf98aa;margin-right:var(--gap,44px);animation:pairBeat 2.4s ease-in-out infinite}
.pair .p2{background:#ffd6e6;box-shadow:0 0 6px #ff9ec9,0 0 14px #ff9ec9aa;animation:pairBeat 2.4s .3s ease-in-out infinite}
.pair em{position:absolute;left:50%;top:50%;width:var(--gap,44px);height:1px;transform:translate(-50%,-50%);background:linear-gradient(90deg,#f2cf9800,#f2cf9866,#ff9ec966,#ff9ec900);opacity:.0;transition:width 1.8s cubic-bezier(.45,0,.2,1),opacity 1.8s}
.pair.close em{opacity:1}
@keyframes pairBeat{50%{opacity:.55;transform:scale(.8)}}
/* ===== bouquet: two lights merge, heartbeat hold, keepsake ===== */
.bq-stage{position:relative;width:min(250px,64vw);margin:0 auto 14px}
.bq-stage .bq-svg{margin:0 auto;width:100%}
.bq-meet{position:absolute;inset:-12% -30% 0;width:160%;height:112%;pointer-events:none;overflow:visible}
.bq-ring{position:absolute;left:50.5%;top:45%;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;border:1.5px solid #ff9ec9;opacity:0;pointer-events:none}
.confide .bq-hint{display:block;font:11px var(--serif);letter-spacing:.2em;color:#e9cfe0;opacity:0;animation:nfSub 1.2s 7s ease-out forwards;margin:-4px 0 10px}
.bq-beat{min-height:1.8em;margin:0 0 4px;font:12.5px/1.8 var(--serif);letter-spacing:.12em;color:#ffd9e6;transition:opacity .8s}
.bq-meetcap{position:absolute;left:0;right:0;top:100%;margin-top:-14px;font:12px var(--serif);letter-spacing:.24em;color:#ffe3d4;opacity:0;pointer-events:none;text-shadow:0 0 12px #0c0a16}
.sig{display:block;width:120px;height:46px;margin:2px auto 6px;overflow:visible}
.sig path{fill:none;stroke:#f2cf98;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 4px #f2cf9888)}
.sig circle{fill:#f2cf98;opacity:0}
.keep-row{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.keep-row .nf-more{margin-top:14px}
.keep{position:fixed;inset:0;z-index:8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:24px;background:#0c0a16f2}
.keep img{width:min(78vw,340px);height:auto;border-radius:14px;box-shadow:0 18px 60px #000a,0 0 0 1px #f7ceb944;opacity:0}
.keep p{margin:0;font:12px var(--serif);letter-spacing:.22em;color:#efd9f2}
.keep-btn{min-height:42px;padding:0 26px;border-radius:22px;border:1px solid #f7ceb977;background:#ffffff12;color:#ffe3d4;font-size:12.5px;letter-spacing:.14em}
@media(prefers-reduced-motion:reduce){.pair i,.pair em{animation:none!important;transition:none!important}.keep img{opacity:1}}
"""
rep('</style>\n<canvas id="bg"', CSS + '</style>\n<canvas id="bg"')

# ---------------------------------------------------------------- HTML
# signal pair in the header (between brand and sound toggle)
rep('<button class="sound" id="sound"', '<div class="pair" id="pair" aria-hidden="true"><i class="p1"></i><em></em><i class="p2"></i></div><button class="sound" id="sound"')
# bouquet: wrap svg in a stage with the merge layer + ring, add hold hint and beat caption
m = re.search(r'<svg class="bq-svg".*?</svg>', s, re.S)
assert m
svg = m.group(0)
s = s.replace(svg, '<div class="bq-stage" id="bqStage">' + svg +
    '<svg class="bq-meet" id="bqMeet" viewBox="-66 -29 352 269" aria-hidden="true"><defs><filter id="goo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur in="SourceGraphic" stdDeviation="4.5"/><feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -9"/></filter><radialGradient id="mgA"><stop offset="0" stop-color="#fff4e2"/><stop offset="1" stop-color="#f2cf98"/></radialGradient><radialGradient id="mgB"><stop offset="0" stop-color="#fff0f6"/><stop offset="1" stop-color="#ff9ec9"/></radialGradient><radialGradient id="mgG"><stop offset="0" stop-color="#fff6ea" stop-opacity=".95"/><stop offset=".35" stop-color="#ffc9dc" stop-opacity=".55"/><stop offset="1" stop-color="#bda6ff" stop-opacity="0"/></radialGradient></defs><circle id="mG" cx="111" cy="108" r="46" fill="url(#mgG)" opacity="0"/>'
    '<g filter="url(#goo)"><circle id="mA" cx="-40" cy="150" r="7" fill="url(#mgA)" opacity="0"/><circle id="mB" cx="260" cy="150" r="7" fill="url(#mgB)" opacity="0"/></g></svg>'
    '<i class="bq-ring" id="bqRing"></i><span class="bq-meetcap" id="bqMeetCap">先把我的信号，放在这里。</span></div>'
    '<small class="bq-hint">按住这束花 · 听一听</small><div class="bq-beat" id="bqBeat" aria-live="polite"></div>', 1)
# confide: hand-drawn signature above the existing sign-off line
rep('<small>—— Lin · 焊这块板子的人</small>',
    '<svg class="sig" id="sig" viewBox="0 0 120 46" role="img" aria-label="Lin"><path d="M20 5C16 15 12 28 11 37C10 43 16 43 24 40C29 38 31 33 33 27C33 32 31 38 34 40C37 42 40 36 42 31C43 36 41 39 43 40C45 33 49 28 53 29C57 30 55 37 56 40C58 43 63 41 68 36"/><path d="M71 33C80 30 92 28 106 27"/><circle cx="34" cy="19" r="1.6"/></svg><small>焊这块板子的人</small>')
# after-bouquet: keepsake button next to 回到夜空
rep('<button class="nf-more nf-back" id="nfBack" hidden>回到夜空</button>',
    '<span class="keep-row"><button class="nf-more nf-back" id="nfBack" hidden>回到夜空</button><button class="nf-more nf-back" id="nfKeep" hidden>把这束花存下来</button></span>')
rep('<div class="petals" id="petals"', '<div class="keep" id="keep" role="dialog" aria-modal="true" aria-label="保存这束花" hidden><img id="keepImg" alt="送给小何的花"><p>长按图片，保存到相册</p><button class="keep-btn" id="keepOk">好</button></div><div class="petals" id="petals"')
# show/hide keepsake button together with 回到夜空
rep("$('nfAfter').hidden=true;$('nfBack').hidden=true;$('nfBack').classList.remove('on');",
    "$('nfAfter').hidden=true;['nfBack','nfKeep'].forEach(id=>{$(id).hidden=true;$(id).classList.remove('on')});")
rep("k.hidden=false;void k.offsetWidth;k.classList.add('on');",
    "k.hidden=false;void k.offsetWidth;k.classList.add('on');const kp=$('nfKeep');kp.hidden=false;void kp.offsetWidth;kp.classList.add('on');")
# expose a tiny hook for the add-on script
rep('window.__sky={resume:resumeAt,', "window.__sky={resume:resumeAt,launch:(x,y,k,i,sc)=>launch(x*W,y*H,k,i,sc),buzz,")

# ---------------------------------------------------------------- JS add-on
ADDON = r"""
// ===== V8 preview add-ons. Anime.js v3.2.2 (MIT) drives the DOM/SVG motion; the canvas engines are untouched. =====
(()=>{'use strict';const $=id=>document.getElementById(id),A=window.anime,RM=matchMedia('(prefers-reduced-motion: reduce)'),rm=()=>RM.matches||!A;
const vib=p=>{try{if(navigator.userActivation?.hasBeenActive!==false)navigator.vibrate?.(p)}catch{}};
// 1) two signals in the header drift closer page by page
const pair=$('pair'),GAP={intro:44,tune:26,letter:10};const setPair=()=>{const st=['intro','tune','letter'].find(id=>$(id).classList.contains('active'))||'intro';pair.style.setProperty('--gap',GAP[st]+'px');pair.classList.toggle('close',st!=='intro')};
new MutationObserver(setPair).observe($('letter'),{attributes:true,attributeFilter:['class']});['intro','tune'].forEach(id=>new MutationObserver(setPair).observe($(id),{attributes:true,attributeFilter:['class']}));setPair();
// 2) gate: the "decoding" line resolves out of circuit glyphs
const GL='0x1F▮▯◆◇⌁⏚01ΩµF';new MutationObserver(ms=>{for(const m of ms)for(const li of m.addedNodes){if(li.nodeType!==1||!/^解码中/.test(li.textContent)||rm())continue;const fin=li.textContent,chars=[...fin];let f=0;const tot=26;const tick=()=>{f++;li.textContent=chars.map((c,i)=>i<4||c===' '||f>tot*i/chars.length+8?c:GL[(Math.random()*GL.length)|0]).join('');if(f<tot+10)setTimeout(tick,34);else li.textContent=fin};tick()}}).observe($('gateLog'),{childList:true});
// 3) confide: the signature draws itself after the last line
const sig=$('sig'),sigPaths=[...sig.querySelectorAll('path')],dot=sig.querySelector('circle');
function drawSig(){if(rm()){sigPaths.forEach(p=>{p.style.strokeDasharray='';p.style.strokeDashoffset=''});dot.style.opacity=1;return}A.remove(sigPaths);sigPaths.forEach(p=>{const L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L});dot.style.opacity=0;
A.timeline({easing:'easeInOutSine'}).add({targets:sigPaths[0],strokeDashoffset:0,duration:1500,delay:$('confide').classList.contains('again')?300:7300}).add({targets:dot,opacity:[0,1],scale:[0,1],duration:260,easing:'easeOutBack'}).add({targets:sigPaths[1],strokeDashoffset:0,duration:520,easing:'easeOutQuad'},'-=60')}
new MutationObserver(()=>{if(!$('confide').hidden)drawSig()}).observe($('confide'),{attributes:true,attributeFilter:['hidden']});
// 4) bouquet: two lights fly in and merge over the rose, then a slow heartbeat you can hold
const mA=$('mA'),mB=$('mB'),cap=$('bqMeetCap'),ring=$('bqRing'),beat=$('bqBeat');let beatTimer=0,beats=0,holdT=0,said=false;
function meet(){A&&A.remove([mA,mB,cap]);if(rm()){cap.style.opacity=.9;return}[mA,mB].forEach(c=>{c.setAttribute('cx',c===mA?-40:260);c.setAttribute('cy',150);c.setAttribute('r',7);c.setAttribute('opacity',0)});cap.style.opacity=0;
A.timeline({easing:'easeInOutCubic'}).add({targets:[mA,mB],opacity:[0,1],duration:500,delay:2300}).add({targets:mA,cx:[-40,106],cy:[{value:96,duration:900},{value:108,duration:900}],duration:1800},'-=100').add({targets:mB,cx:[260,116],cy:[{value:124,duration:900},{value:108,duration:900}],duration:1800},'-=1800')
.add({targets:[mA,mB],r:[{value:10,duration:260,easing:'easeOutQuad'},{value:6,duration:700,easing:'easeInOutSine'}]}).add({targets:$('mG'),opacity:[{value:1,duration:420,easing:'easeOutQuad'},{value:0,duration:2200,easing:'easeInOutSine'}],r:[20,58],duration:2620,easing:'easeOutCubic'},'-=800').add({targets:cap,opacity:[0,.95],translateY:[6,0],duration:900,easing:'easeOutCubic',begin:()=>vib([10,90,16])},'-=2300')
.add({targets:[mA,mB],opacity:0,r:3,duration:1400,easing:'easeInSine'},'+=150').add({targets:cap,opacity:0,duration:900,easing:'easeInSine'},'+=1200')}
function pulse(){const big=beats%2===0;if(!rm())A({targets:ring,scale:[.4,big?2.6:2],opacity:[big?.9:.6,0],duration:big?900:700,easing:'easeOutCubic'});if(!rm())A({targets:'#bqStage',scale:[1,big?1.035:1.02,1],duration:big?320:260,easing:'easeOutQuad'});vib(big?18:10)}
function startBeat(){if(beatTimer)return;beats=0;const step=()=>{pulse();beats++;const gap=beats%2?190:Math.max(560,900-beats*22);beatTimer=setTimeout(step,gap);if(beats===6&&!said){said=true;beat.style.opacity=0;beat.textContent='心跳 72 → 96 BPM：离你近一点，就会这样。';requestAnimationFrame(()=>beat.style.opacity=1)}};step()}
function stopBeat(){clearTimeout(holdT);clearTimeout(beatTimer);beatTimer=0;holdT=0}
const stage=$('bqStage');stage.style.touchAction='none';stage.addEventListener('pointerdown',e=>{stage.setPointerCapture?.(e.pointerId);holdT=setTimeout(startBeat,350)});['pointerup','pointercancel','lostpointercapture'].forEach(k=>stage.addEventListener(k,stopBeat));stage.addEventListener('contextmenu',e=>e.preventDefault());
new MutationObserver(()=>{if(!$('bouquet').hidden){said=false;beat.textContent='';meet()}else stopBeat()}).observe($('bouquet'),{attributes:true,attributeFilter:['hidden']});
// 5) keepsake: render the bouquet + a few words into a picture she can long-press to save (all local)
function poster(withSvg=true){return new Promise(res=>{const W=720,H=1080,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
const bgr=x.createLinearGradient(0,0,W,H);bgr.addColorStop(0,'#2a1c36');bgr.addColorStop(.55,'#171425');bgr.addColorStop(1,'#302940');x.fillStyle=bgr;x.fillRect(0,0,W,H);
[[.12,.12,'rgba(173,101,140,.55)',.55],[.95,.28,'rgba(111,116,175,.55)',.6],[.5,.95,'rgba(84,53,95,.9)',.55]].forEach(([u,v,col,r])=>{const g=x.createRadialGradient(u*W,v*H,0,u*W,v*H,r*W);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,W,H)});
for(let i=0;i<70;i++){x.globalAlpha=.25+Math.random()*.6;x.fillStyle='#ecdfff';x.beginPath();x.arc(Math.random()*W,Math.random()*H*.62,Math.random()*1.6+.3,0,6.283);x.fill()}x.globalAlpha=1;
x.strokeStyle='rgba(242,207,152,.45)';x.lineWidth=1.5;x.strokeRect(28,28,W-56,H-56);x.strokeStyle='rgba(242,207,152,.2)';x.strokeRect(40,40,W-80,H-80);
const svg=document.querySelector('#bouquet .bq-svg').cloneNode(true);svg.setAttribute('xmlns','http://www.w3.org/2000/svg');svg.setAttribute('width','440');svg.setAttribute('height','480');svg.removeAttribute('class');
svg.querySelectorAll('*').forEach(n=>{n.removeAttribute('class');n.style.removeProperty('animation-delay')});
const img=new Image();const done=()=>{x.textAlign='center';x.fillStyle='#fff3ec';x.font='400 54px "Gift Serif","Songti SC","Noto Serif CJK SC","STSong","SimSun",serif';x.shadowColor='rgba(247,206,185,.6)';x.shadowBlur=24;x.fillText('To 小何 · 2027',W/2,140);x.shadowBlur=0;
x.font='26px "Gift Serif","Songti SC","Noto Serif CJK SC","STSong","SimSun",serif';x.fillStyle='#f6d8e5';x.fillText('中间只放了一枝玫瑰，花语是：你是唯一。',W/2,760);x.fillText('旁边那些满天星——是我。',W/2,804);
x.font='22px "Gift Serif","Songti SC","Noto Serif CJK SC","STSong","SimSun",serif';x.fillStyle='#f2cf98';const d=new Date();x.fillText('—— Lin · '+d.getFullYear()+'.'+(d.getMonth()+1)+'.'+d.getDate(),W/2,872);
x.font='14px ui-monospace,Consolas,monospace';x.fillStyle='rgba(242,207,152,.55)';x.fillText('AURORA EDITION · NO. 001 · 13.56 MHz',W/2,H-62);
try{res(c.toDataURL('image/jpeg',.92))}catch{res(withSvg?poster(false):'')}};
if(!withSvg){done();return}img.onload=()=>{try{x.drawImage(img,(W-440)/2,200,440,480)}catch{}done()};img.onerror=done;img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(svg))})}
$('nfKeep').addEventListener('click',async()=>{const k=$('keep'),im=$('keepImg');try{await document.fonts.load('54px "Gift Serif"','小何')}catch{}const url=await poster();if(!url)return;im.src=url;k.hidden=false;window.__sky?.buzz?.(14);if(!rm())A({targets:im,opacity:[0,1],scale:[.92,1],rotate:[-1.5,0],duration:900,easing:'easeOutExpo'});else im.style.opacity=1;$('keepOk').focus({preventScroll:true})});
$('keepOk').addEventListener('click',()=>{$('keep').hidden=true;$('nfKeep').focus({preventScroll:true})});
})();
"""
rep("try{window.__bootOff&&window.__bootOff()}catch(e){}\n</script></body></html>",
    ADDON + "try{window.__bootOff&&window.__bootOff()}catch(e){}\n</script></body></html>")
# inline anime.js before the main script (keeps its MIT licence header)
rep('<script>window.__prog=', '<script>\n' + anime + '\n</script>\n<script>window.__prog=')

# ================================================================ V9: visual redesign layered on top (tools/v9/)
sys.path.insert(0, str(ROOT / 'tools' / 'v9'))
sys.dont_write_bytecode = True
import art
V9 = ROOT / 'tools' / 'v9'
rep('</style>\n<canvas id="bg"', (V9 / 'style.css').read_text(encoding='utf8') + '</style>\n<canvas id="bg"')
hills = ('<svg class="hills" viewBox="0 0 400 300" preserveAspectRatio="none" aria-hidden="true"><path class="h1" d="M0 92C60 40 110 48 160 78C210 106 250 40 310 34C350 30 380 54 400 70V300H0Z"/>'
         '<path class="h2" d="M0 142C50 118 90 96 150 116C220 140 260 96 320 104C360 110 384 128 400 134V300H0Z"/><path class="h3" d="M0 196C70 160 130 168 200 184C270 200 330 160 400 172V300H0Z"/>'
         '<g class="win"><rect x="58" y="133" width="2" height="2.600"/><rect x="63" y="134" width="2" height="2.600"/><rect x="322" y="122" width="2" height="2.600"/><rect x="286" y="124" width="1.800" height="2.400"/></g></svg>')
rep('<canvas id="bg"', art.DEFS + art.lot_symbols() + '<div class="skyset" aria-hidden="true"><div class="sk dusk"></div><div class="sk late"></div><div class="sk deep"></div><div class="stars"></div><div class="clouds"><i class="cloud a"></i><i class="cloud b"></i><i class="cloud c"></i></div>' + hills + '</div><canvas id="bg"')
# snow globe
gscene = ('<svg class="gscene" viewBox="0 0 200 200"><circle cx="148" cy="52" r="13" fill="#fff6df"/><circle cx="148" cy="52" r="22" fill="#fff6df" opacity=".25"/><path d="M0 128C40 108 70 118 104 122C140 126 168 104 200 116V200H0Z" fill="#c69ad0" opacity=".65"/>'
          '<g fill="#6c8f8a"><path d="M36 150L50 112L64 150ZM39 134L50 98L61 134Z"/></g><g fill="#fff" opacity=".85"><path d="M46 109L50 98L54 109Q50 106 46 109ZM43 125L47 117Q50 121 54 118L57 125Q50 121 43 125Z"/></g><g><circle cx="46" cy="130" r="1.700" fill="#ffd970"/><circle cx="54" cy="138" r="1.700" fill="#ff9fb4"/><circle cx="51" cy="120" r="1.500" fill="#ffd970"/><circle cx="44" cy="145" r="1.600" fill="#ff9fb4"/></g>'
          '<g fill="#7fa39a"><path d="M150 152L160 124L170 152Z"/></g><path d="M157 132L160 124L163 132Q160 130 157 132Z" fill="#fff"/><path d="M0 160C46 140 78 150 108 150C146 150 170 142 200 156V200H0Z" fill="#fff8f6"/><path d="M0 174C60 160 130 172 200 168V200H0Z" fill="#f3dcea"/></svg>')
rep('<div class="orb"><span class="orb-mark">H.</span></div>', '<div class="globe" id="globe">' + gscene + art.lion_front() + '<canvas id="snow"></canvas></div><span class="say" id="say" aria-hidden="true"></span>')
rep("orb.addEventListener('click',()=>$('start').click());orb.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();$('start').click()}});", '')
rep("'触碰光球，开启序章'", "'水晶球里的小狮子，摇一摇或点一下'")
# envelope + lion on the card
wax = '<defs><radialGradient id="wax" cx=".35" cy=".28" r=".9"><stop offset="0" stop-color="#e8708a"/><stop offset=".45" stop-color="#b83255"/><stop offset="1" stop-color="#7a1735"/></radialGradient></defs>'
E = 'viewBox="0 0 330 256" preserveAspectRatio="none" aria-hidden="true"'
rep('<div class="card-tilt" id="tilt">', f'<svg class="env-l env-back" {E}><defs><linearGradient id="evA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1ec"/><stop offset=".55" stop-color="#f9dce1"/><stop offset="1" stop-color="#e6c3dc"/></linearGradient><linearGradient id="evB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe4e4"/><stop offset="1" stop-color="#f0c9d3"/></linearGradient><linearGradient id="evC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6f1"/><stop offset="1" stop-color="#f3cfd7"/></linearGradient><pattern id="evP" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#8f3a5c"/><path d="M0 0V14M7 0V14" stroke="#f2cf98" stroke-opacity=".45" stroke-width=".8"/></pattern></defs><rect width="330" height="256" rx="12" fill="url(#evP)"/></svg><div class="card-tilt" id="tilt">')
m = re.search(r'(ALWAYS ON / 2027</span></div></div></div>)</div>', s); assert m
s = s.replace(m.group(0), m.group(1) + f'<svg class="env-l env-front" {E}><path d="M0 5V244Q0 256 12 256H318Q330 256 330 244V5L178 132Q165 142 152 132Z" fill="url(#evA)"/><path d="M3 252L140 122M327 252L190 122" stroke="#d7a6b8" stroke-opacity=".6" fill="none"/><path d="M6 254L150 140Q165 130 180 140L324 254Q322 256 318 256H12Q8 256 6 254Z" fill="url(#evB)"/><path d="M6 254L150 140Q165 130 180 140L324 254" fill="none" stroke="#fff" stroke-opacity=".8"/></svg><svg class="env-l env-flap" {E}><path d="M12 0H318Q330 0 328 9L184 150Q165 167 146 150L2 9Q0 0 12 0Z" fill="url(#evC)" stroke="#e7bccb" stroke-width=".8"/><path d="M18 8H312L178 140Q165 152 152 140Z" fill="none" stroke="#d9a35f" stroke-opacity=".55"/></svg><button class="env-seal" id="envSeal" aria-label="拆开火漆，打开信封"><svg class="sa" viewBox="0 0 78 78" aria-hidden="true">{wax}{art.seal_face()}</svg><svg class="sb" viewBox="0 0 78 78" aria-hidden="true">{art.seal_face()}</svg></button></div><p class="env-hint">轻触火漆，拆开这封信</p>', 1)
rep('<p id="frontcopy">', '<span class="card-lion" aria-hidden="true">' + art.lion_front() + '</span><p id="frontcopy">')
# fortune cards
rep('<div class="lot-card">', '<div class="lot-card"><i class="lot-face" aria-hidden="true"><svg viewBox="0 0 120 120"><use href="#lotRays"/><use href="#lotA2"/></svg></i><i class="lot-foil" aria-hidden="true"></i>')
rep('<span class="lot-rank" id="lotRank">', '<svg class="lot-art" viewBox="0 0 120 120" aria-hidden="true"><use class="rays" href="#lotRays"/><use id="lotArt" href="#lotA0"/></svg><span class="lot-rank" id="lotRank">')
rep('<p class="wish-msg" id="wishmsg" aria-live="polite"></p>', '<p class="wish-msg" id="wishmsg" aria-live="polite"></p><div class="lot-shelf" id="lotShelf" aria-hidden="true"></div>')
# bouquet
bq = re.search(r'<svg class="bq-svg".*?</svg>', s, re.S).group(0)
s = s.replace(bq, art.bouquet(), 1)
# the hill with two lions
rep('<div class="night-space"></div>', '<div class="night-space"></div><div class="watch" id="watch" aria-hidden="true"><svg class="ground" viewBox="0 0 400 200" preserveAspectRatio="none"><path d="M0 40C80 12 140 4 200 4S320 12 400 40V200H0Z" fill="#17122e"/><path d="M0 40C80 12 140 4 200 4S320 12 400 40" fill="none" stroke="#8f78c8" stroke-opacity=".5" stroke-width="1.200" vector-effect="non-scaling-stroke"/><g opacity=".7"><circle cx="40" cy="34" r="1.5" fill="#ff9fb4"/><circle cx="72" cy="30" r="1.5" fill="#ffe6b4"/><circle cx="96" cy="24" r="1.5" fill="#fff"/><circle cx="128" cy="20" r="1.5" fill="#ff9fb4"/><circle cx="262" cy="16" r="1.5" fill="#ffe6b4"/><circle cx="290" cy="22" r="1.5" fill="#fff"/><circle cx="322" cy="26" r="1.5" fill="#ff9fb4"/><circle cx="356" cy="38" r="1.5" fill="#ffe6b4"/><circle cx="20" cy="48" r="1.5" fill="#fff"/><circle cx="308" cy="44" r="1.5" fill="#ffd9dc"/><circle cx="112" cy="44" r="1.5" fill="#ffd9dc"/></g></svg><div class="pal her">' + art.lion_back() + '</div><div class="pal him">' + art.lion_back(True) + '</div></div>')
# taps leave four-point stars
rep("s.beginPath();s.arc(o.x,o.y,o.size*.7,0,TAU);s.fill()", "if(o.size>1.15){const q=o.size*2.7,z=q*.24;s.beginPath();s.moveTo(o.x,o.y-q);s.lineTo(o.x+z,o.y-z);s.lineTo(o.x+q,o.y);s.lineTo(o.x+z,o.y+z);s.lineTo(o.x,o.y+q);s.lineTo(o.x-z,o.y+z);s.lineTo(o.x-q,o.y);s.lineTo(o.x-z,o.y-z);s.closePath();s.fill()}else{s.beginPath();s.arc(o.x,o.y,o.size*.7,0,TAU);s.fill()}")
rep("try{window.__bootOff&&window.__bootOff()}catch(e){}\n</script></body></html>", (V9 / 'script.js').read_text(encoding='utf8') + "try{window.__bootOff&&window.__bootOff()}catch(e){}\n</script></body></html>")

out = ROOT / 'preview' / 'index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(s, encoding='utf8', newline='\n')
print('wrote', out, len(s.encode('utf8')), 'bytes')
