import sys
V=sys.argv[1]  # before | after
after = V=='after'
css = r'''
@font-face{font-family:"Instrument Sans";src:url(instrument-sans.woff2) format("woff2");font-weight:400 700;font-display:swap}
:root{--umber:#3A2420;--bone:#F3E9DF;--clay:#A9472A;--ink:#241713;--muted:#5E4A42;--r:40px}
*{box-sizing:border-box;margin:0}
html,body{background:#2a1a16}
body{font-family:"Instrument Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased;display:grid;place-items:center;min-height:100vh}
.frame{position:relative;width:1250px;height:1000px;overflow:hidden;color:var(--ink)}
.bg{position:absolute;inset:-60px;background:url(brick.jpg) center/cover;filter:brightness(.62) saturate(1.05)}
.card{position:absolute;border-radius:var(--r);will-change:transform,opacity}
.a{left:110px;top:92px;width:500px;height:540px;background:var(--bone);overflow:hidden}
.a .head{background:var(--umber);color:var(--bone);height:170px;padding:44px 44px 0;font-size:38px;line-height:1.12;font-weight:600;letter-spacing:-.01em}
.a .body{padding:34px 44px;font-size:20px}
.row{display:flex;justify-content:space-between;align-items:baseline}
.k{font-weight:600;color:var(--muted);font-size:18px}
.no{color:#8A2F17;font-weight:600}
hr{border:0;border-top:1px solid rgba(36,23,19,.22);margin:20px 0}
.addr{color:var(--muted);line-height:1.45;margin-top:6px}
.tot{font-size:30px;font-weight:600;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.btn{display:inline-block;margin-top:22px;background:var(--clay);color:#fff;font-weight:600;font-size:20px;padding:16px 32px;border-radius:999px}
.b{left:650px;top:92px;width:490px;height:816px;background:var(--clay);color:#fff;padding:44px}
.tag{display:inline-block;background:var(--umber);color:var(--bone);font-size:18px;font-weight:600;padding:10px 20px;border-radius:999px}
.win{position:absolute;left:44px;right:44px;top:120px;height:330px;border-radius:28px;background:url(brick.jpg) 35% 40%/200% auto;box-shadow:inset 0 0 0 1px rgba(255,255,255,.18)}
.num{position:absolute;left:44px;top:480px;font-size:150px;line-height:1;font-weight:500;letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.unit{position:absolute;left:48px;top:650px;font-size:32px;font-weight:500}
.sub{position:absolute;left:48px;top:700px;font-size:20px;color:#fff;opacity:.92}
.c{left:110px;top:668px;width:500px;height:240px;background:var(--umber);color:var(--bone);padding:36px 44px}
.steps{display:flex;gap:10px;margin-top:22px}
.st{flex:1;font-size:18px;font-weight:600}
.bar{height:10px;border-radius:999px;background:rgba(243,233,223,.22);margin-bottom:10px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--bone);border-radius:999px;width:0}
.c h3{font-size:30px;font-weight:600;letter-spacing:-.01em}
.note{position:absolute;left:44px;bottom:30px;font-size:16px;opacity:.9}
.credit{position:absolute;right:20px;bottom:14px;font-size:14px;color:#F3E9DF;background:rgba(36,23,19,.78);padding:5px 12px;border-radius:999px}
'''
if not after:
    css += '''
.a{box-shadow:0 30px 60px rgba(0,0,0,.4)} .b{box-shadow:0 30px 60px rgba(0,0,0,.4)} .c{box-shadow:0 30px 60px rgba(0,0,0,.4)}
.sub,.note{opacity:.6} .st{opacity:.5} .k{color:#9a8a80} .btn{box-shadow:0 14px 24px rgba(0,0,0,.3)}
.tag{background:rgba(255,255,255,.25)} .credit{display:none}
'''
if after:
    css += '''
.bg::after{content:"";position:absolute;inset:0;background:rgba(36,23,19,.5)}
.a{height:600px}.a .head{text-wrap:balance;height:160px;padding-top:40px}
.a .body{padding:28px 44px}
.b{height:816px}.win{background-position:62% 30%;background-size:420% auto;height:300px;top:112px}
.num{top:450px}.unit{top:618px}.sub{top:668px}
.c{top:732px;height:176px;padding:30px 44px}.steps{margin-top:16px}
'''
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Matofali, bricks tracked from kiln to site (practice concept)</title><style>{css}</style></head><body>
<main class="frame" id="f">
<div class="bg" role="img" aria-label="Close-up of stacked fired-clay bricks"></div>
<section class="card a" id="a" aria-label="Your order">
 <div class="head">Your bricks are on the way</div>
 <div class="body">
  <div class="row"><span class="k">Your order</span><span class="no">order no. 4978</span></div>
  <hr><div style="font-weight:600">1,200 clay bricks, 2 pallets</div>
  <div class="k" style="margin-top:14px">Delivery address</div><div class="addr">Plot 14, Kicukiro<br>Kigali</div>
  <hr><div class="row"><span class="k">Total</span><span class="tot">RWF 288,000</span></div>
  <span class="btn">Track the lorry</span>
 </div>
</section>
<section class="card b" id="b" aria-label="Bricks delivered">
 <span class="tag">Concept</span>
 <div class="win"></div>
 <div class="num" id="n" aria-live="off">0</div>
 <div class="unit">bricks</div>
 <div class="sub">on site by 3:30 PM</div>
</section>
<section class="card c" id="c" aria-label="Delivery progress">
 <h3 id="status">Fired at the kiln</h3>
 <div class="steps">
  <div class="st"><div class="bar"><i id="s0"></i></div>Kiln</div>
  <div class="st"><div class="bar"><i id="s1"></i></div>Lorry</div>
  <div class="st"><div class="bar"><i id="s2"></i></div>Site</div>
 </div>
</section>
<div class="credit">Concept for practice. Brick photo from our own library.</div>
</main>
<script>
const $=id=>document.getElementById(id), L=8; // loop length, seconds
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const spring=x=>{{x=clamp(x);return x>=1?1:1-Math.exp(-6.5*x)*Math.cos(9*x)}}; // light overshoot, settles
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
// one value (t) drives every linked element
function render(t){{
  t=reduce?5:t%L;
  const prog=clamp((t-1.2)/4.2); // 0..1 delivery progress
  const out=clamp((t-7.2)/0.6);
  [['a',0.1],['b',0.3],['c',0.5]].forEach(([id,d])=>{{
    const p=reduce?1:spring((t-d)/0.9), e=$(id);
    e.style.opacity=clamp(p*1.4)*(1-out);
    e.style.transform=`translateY(${{(1-p)*36}}px) scale(${{0.96+0.04*p}})`;
  }});
  $('n').textContent=Math.round(1200*prog*(2-prog)).toLocaleString('en-US');
  ['s0','s1','s2'].forEach((id,i)=>$(id).style.width=(clamp(prog*3-i)*100)+'%');
  $('status').textContent=prog<0.33?'Fired at the kiln':prog<0.99?'On the lorry':'Delivered to site';
}}
const q=new URLSearchParams(location.search);
if(q.has('t')){{render(parseFloat(q.get('t')));window.render=render}}
else{{window.render=render;(function loop(ms){{render(ms/1000);requestAnimationFrame(loop)}})(0)}}
</script></body></html>'''
open(f'{V}.html','w').write(html)
