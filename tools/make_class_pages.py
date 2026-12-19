import re, os
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
s=open(R+'sales-page.html',encoding='utf-8').read()
HEAD=s[s.index('<link'):s.index('</style>')+8]
def sec(a,b): return s[s.index(a):s.index(b)]
RESULTS=sec('<!-- ============ RESULTS ============ -->','<!-- ============ VIDEO TESTIMONIALS')
WRITTEN=sec('<!-- ============ WRITTEN TESTIMONIALS','<!-- ============ CLIENT WINS')
WINS=sec('<!-- ============ CLIENT WINS','<!-- ============ FAQ')
assert 'class="card elx"' not in WINS

CLASS_CSS='''<style>
body *:has(.ram){padding:0!important;margin:0!important;max-width:none!important;border:0!important;box-shadow:none!important}
.ram h1,.ram h2,.ram h3,.ram .lead,.ram .vidlbl,.ram .t,.ram .t2,.ram .sub2,.ram .eyebrow{text-wrap:balance}
.ram p,.ram li,.ram blockquote,.ram .cap{text-wrap:pretty}
.ram .vtop{display:inline-flex;flex-direction:column;align-items:center;gap:4px;border:1px solid var(--line);background:var(--ink);border-radius:14px;padding:10px 18px}
.ram .vtop .r1{display:flex;align-items:center;gap:8px;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--pearl)}
.ram .vtop .r2{font-size:11.5px;color:var(--muted)}
.ram .vtop .dot{width:8px;height:8px;border-radius:50%;background:#E5484D;animation:ram-blink 1.6s infinite}
@keyframes ram-blink{0%{box-shadow:0 0 0 0 rgba(229,72,77,.6);opacity:1}50%{opacity:.45}70%{box-shadow:0 0 0 8px rgba(229,72,77,0)}100%{opacity:1}}
.ram .hero .eyebrow{margin-top:22px}
.ram .hero h1{max-width:1000px;font-size:clamp(26px,4.2vw,50px);line-height:1.12;text-wrap:balance}
.ram .hero h1 .ln{display:block}
.ram .hero .sub2{margin:16px auto 0;max-width:720px;font-size:17px;color:var(--pearl2);text-wrap:balance}
.ram .hero .sub2 b{color:var(--pearl)}
.ram .kit{display:grid;gap:14px;margin-top:40px;text-align:left}
.ram .kit-item{display:grid;grid-template-columns:64px 1fr;gap:16px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px}
.ram .kno{font-size:30px;font-weight:800;line-height:1}
.ram .ktag{font-size:11px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--gold)}
.ram .kit-item h3{font-size:19px;margin-top:6px;color:var(--pearl)}
.ram .kit-item p{margin-top:6px;font-size:15px}
.ram .total{margin-top:26px;text-align:center}
.ram .total .now{font-size:30px;font-weight:800;color:var(--pearl)}
.ram .total .note{margin-top:8px;font-size:14px;color:var(--muted)}
.ram .cred{max-width:720px;margin:26px auto 0;border:1px dashed rgba(201,151,31,.6);border-radius:16px;padding:20px 24px;background:rgba(201,151,31,.05);color:var(--pearl);font-size:15px;text-align:center}
.ram .tysteps{display:grid;gap:14px;margin-top:40px;text-align:left;max-width:760px;margin-left:auto;margin-right:auto}
.ram .tystep{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px}
.ram .tystep .sn{font-size:12px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}
.ram .tystep h3{font-size:20px;margin-top:8px}
.ram .tystep p{margin-top:8px;font-size:15px}
.ram .tystep .btn{margin-top:18px}
.ram .calbox{max-width:1000px;margin:40px auto 0;border-radius:18px;overflow:hidden;border:1px solid rgba(201,151,31,.45);background:#fff;height:760px}
.ram .calbox iframe{width:100%;height:100%;border:0;display:block}
@media (max-width:767px){
  .ram .hero{padding-top:30px}
  .ram .vtop .r1{font-size:10px;letter-spacing:.1em}.ram .vtop .r2{font-size:10.5px}
  .ram .hero h1{font-size:26px}
  .ram .hero h1 .ln{display:inline}
  .ram .hero .sub2{font-size:15px}
  .ram .kit-item{grid-template-columns:1fr;gap:6px;padding:18px}
  .ram .kno{font-size:24px}
  .ram .kit-item h3{font-size:17px}
  .ram .calbox{height:1050px}
}
</style>'''

NAV='''  <header class="nav"><div class="wrap">
    <a href="#top" class="ram-mark" aria-label="Rap Ads Media"><span class="ra"><span class="r">R</span><span class="a">A</span></span><span class="wm">RAP ADS MEDIA</span></a>
    {btn}
  </div></header>
'''
BADGE='<div class="vtop"><div class="r1"><span class="dot"></span>Live Class: <span data-classdate>Tuesday &middot; 7:00 PM ET</span></div><div class="r2">Never Film Ads Again Masterclass</div></div>'

CLASS_JS='''<script>
(function(){
  /* Weekly live class: every Tuesday 7:00 PM America/New_York. Rolls to the next week 90 minutes after start. */
  function next(){var tz='America/New_York',now=new Date();
    function parts(dt){var o={};new Intl.DateTimeFormat('en-US',{timeZone:tz,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23',weekday:'short'}).formatToParts(dt).forEach(function(x){o[x.type]=x.value});return o;}
    function off(dt){var p=parts(dt);return (Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second)-dt.getTime())/60000;}
    var p=parts(now),wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday),add=(2-wd+7)%7;
    for(var k=0;k<3;k++){var g=Date.UTC(+p.year,+p.month-1,+p.day+add+7*k,19,0,0);var t=new Date(g-off(new Date(g))*60000);if(t.getTime()+90*60000>now.getTime())return t;}}
  var d=next(); if(d){var lbl=d.toLocaleString('en-US',{weekday:'long',month:'short',day:'numeric',timeZone:'America/New_York'});
    document.querySelectorAll('.ram [data-classdate]').forEach(function(e){e.textContent=lbl+' \\u00b7 7:00 PM ET';});
    document.querySelectorAll('.ram [data-classday]').forEach(function(e){e.textContent=lbl;});}
  var h=[6,10,14,18,22,26,30,34,30,26,22,18,14,10,6];
  document.querySelectorAll('.ram [data-wave]').forEach(function(w){if(w.dataset.done)return;w.dataset.done=1;h.forEach(function(v,i){var b=document.createElement('i');b.style.height=v+'px';b.style.backgroundPosition=(i*7)+'% 0';w.appendChild(b);});});
  document.querySelectorAll('.ram a[href="#checkout"]').forEach(function(a){if(a.dataset.done)return;a.dataset.done=1;a.addEventListener('click',function(e){var t=document.getElementById('ra-checkout')||document.querySelector('.c-order-form');if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});});});
})();
</script>'''

def top(cfg):
    items=''.join(f'''
      <div class="kit-item"><div class="kno goldtext">{n}</div><div class="kbody">
        <span class="ktag">{t}</span>
        <h3>{h}</h3><p>{p}</p></div></div>''' for n,t,h,p in cfg['kit'])
    cred=f'\n    <div class="cred">{cfg["cred"]}</div>' if cfg.get('cred') else ''
    return f'''<!-- {cfg["name"]} (top block, above the GHL order form). Source: github.com/keepshiningmedia/rapads-pages -->
{HEAD}
{CLASS_CSS}
<div class="ram">
{NAV.format(btn='<a class="btn" href="#checkout">'+cfg["navbtn"]+'</a>')}
  <section class="hero" id="top"><div class="wrap">
    {BADGE}
    <div><span class="eyebrow">{cfg["eyebrow"]}</span></div>
    <h1>{cfg["h1"]}</h1>
    <p class="sub2">{cfg["sub"]}</p>
  </div></section>

  <section style="padding-top:70px"><div class="wrap center narrow">
    <span class="eyebrow">{cfg["kit_eyebrow"]}</span>
    <h2>{cfg["kit_h2"]}</h2>
    <div class="kit">{items}
    </div>{cred}
    <div class="total"><div class="now">Yours Today: <span class="goldtext">{cfg["price"]}</span></div><div class="note">{cfg["note"]}</div></div>
    <div id="ra-checkout" style="margin-top:56px"><h2>{cfg["co_h2"]}</h2><p class="lead narrow">One-time payment. Takes about 30&nbsp;seconds.</p></div>
  </div></section>
</div>
{CLASS_JS}
<script>(function(T){{function s(){{if(document.title!==T)document.title=T;}}s();var n=0,i=setInterval(function(){{s();if(++n>30)clearInterval(i);}},500);try{{new MutationObserver(s).observe(document.querySelector('title')||document.head,{{childList:true,subtree:true,characterData:true}});}}catch(e){{}}}})({cfg['title']!r});</script>
'''

FINALSALE='''<style>.c-order-form{max-width:680px!important;width:calc(100% - 32px)!important;margin:24px auto 0!important;border-radius:20px!important;overflow:hidden!important;border:1px solid rgba(201,151,31,.55)!important;box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 6px rgba(201,151,31,.07)!important;background:#fff!important}.c-order-form .order-form__surface{padding:28px 30px 24px!important}@media(max-width:600px){.c-order-form .order-form__surface{padding:20px 16px!important}}.c-section:has(.c-order-form),.c-section:has(.c-order-form) .c-row,.c-section:has(.c-order-form) .c-column,.c-section:has(.c-order-form) .inner{background:#0B0B0C!important}.c-section:has(.c-order-form){padding:8px 0 70px!important}.c-order-form .ra-final{margin:10px 0 0;text-align:center;font-size:13px;line-height:1.5;color:#BDBDC2;font-family:Montserrat,system-ui,sans-serif}.c-order-form .ra-final a{color:#C9971F;text-decoration:underline}</style>
<script>
(function(){
  var LBL=(document.currentScript&&document.currentScript.getAttribute('data-btn'))||'';
  function label(){if(!LBL)return;document.querySelectorAll('.c-order-form .order-form__cta-text > span').forEach(function(t){if(t.textContent!==LBL)t.textContent=LBL;});}
  function add(){label();var f=document.querySelector('.c-order-form .order-form__footer');if(!f||f.parentNode.querySelector('.ra-final'))return;
    var p=document.createElement('p');p.className='ra-final';p.innerHTML='All sales final. See our <a href="https://rapads.co/terms-of-service" target="_blank" rel="noopener">Terms of Service</a>.';f.insertAdjacentElement('afterend',p);}
  add();var n=0,t=setInterval(function(){add();if(++n>40)clearInterval(t);},500);
  try{new MutationObserver(add).observe(document.body,{childList:true,subtree:true});}catch(e){}
})();
</script>'''

FOOT='''  <footer class="foot"><div class="wrap">
    <a href="#top" class="ram-mark"><span class="ra"><span class="r">R</span><span class="a">A</span></span><span class="wm">RAP ADS MEDIA</span></a>
    <div class="links"><a href="https://rapads.co/privacy">Privacy</a><a href="https://rapads.co/terms-of-service">Terms</a><a href="mailto:carson@rapads.co">Contact</a></div>
    <p class="disc">Results shown are from specific clients and are not typical. Outcomes depend on your offer, budget, market and many other factors. No guarantee of income or results is made or implied.</p>
    <p class="disc">This site is not a part of the Facebook website or Meta Platforms, Inc., and is not endorsed by Facebook in any way.</p>
    <p class="disc">&copy; 2026 Rap Ads Media. RapAds.co</p>
  </div></footer>
'''

def proof(cfg):
    return f'''<!-- {cfg["name"]} (bottom block, below the GHL order form). Source: github.com/keepshiningmedia/rapads-pages -->
{HEAD}
{CLASS_CSS}
<div class="ram">
{RESULTS}
{WRITTEN}
{WINS}
  <div class="final">
    <span class="wave" data-wave></span>
    <h2>{cfg["final_h2"]}</h2>
    <p class="lead narrow">{cfg["final_p"]}</p>
    <div class="cta-row" style="padding-top:36px"><a class="btn" href="#checkout">{cfg["navbtn"]}</a></div>
  </div>
{FOOT}</div>
{CLASS_JS}
{FINALSALE.replace('<script>','<script data-btn="'+cfg['btnlbl']+'">',1)}
'''

def thanks(cfg):
    return f'''<!-- {cfg["name"]} (full page). Source: github.com/keepshiningmedia/rapads-pages -->
{HEAD}
{CLASS_CSS}
<div class="ram">
{NAV.format(btn='')}
  <section class="hero" id="top"><div class="wrap">
    {BADGE}
    <h1 style="margin-top:22px">{cfg["h1"]}</h1>
    <p class="sub2">{cfg["sub"]}</p>
  </div></section>
  <section style="padding-top:50px"><div class="wrap center">
{cfg["body"]}
  </div></section>
  <div style="height:90px"></div>
{FOOT}</div>
{CLASS_JS}
<script>(function(T){{function s(){{if(document.title!==T)document.title=T;}}s();var n=0,i=setInterval(function(){{s();if(++n>30)clearInterval(i);}},500);try{{new MutationObserver(s).observe(document.querySelector('title')||document.head,{{childList:true,subtree:true,characterData:true}});}}catch(e){{}}}})({cfg['title']!r});</script>
'''

REPLAY=dict(name='Replay Checkout (rapads.co/replay)',btnlbl='Yes! Get The Replay',title='Lifetime Replay: Never Film Ads Again Masterclass',navbtn='Get The Replay',eyebrow='Lifetime Replay Access',
  h1='<span class="ln">Keep The Never Film Ads Again</span> <span class="ln">Masterclass Recording Forever</span> <span class="ln"><span class="goldtext">For Just $47</span></span>',
  sub='<b>There are no free replays.</b> Get lifetime access to the recording so you can come back to it&nbsp;anytime.',
  kit_eyebrow='The Lifetime Replay',kit_h2='Everything You Get',
  kit=[('01','Full Recording','The Entire Class, Start To Finish','Every part of the Never Film Ads Again Masterclass, recorded live on <span data-classday>Tuesday</span>.'),
       ('02','Lifetime Access','Yours To Keep, Forever','Rewatch it whenever you sit down to plan your next batch of ads. It never expires.'),
       ('03','What You Learn','How To Cut Your CPA By 50%+','How to lower your ad costs on Meta without filming any of your own&nbsp;ads.')],
  price='$47',note='Your replay link is emailed to you after the live class&nbsp;ends.',co_h2='Input Your Info Below &amp; Get The Replay',
  final_h2='Keep The Class Forever',final_p='Lifetime access to the full Never Film Ads Again Masterclass recording, for just $47.')
CALL=dict(name='Call Checkout (rapads.co/call)',btnlbl='Yes! Book My Call',title='1-On-1 Implementation Call With Carson',navbtn='Book Your Call',eyebrow='1-On-1 With Carson',
  h1='<span class="ln">Get A 1-On-1 Implementation</span> <span class="ln">Call With Carson</span> <span class="ln"><span class="goldtext">For Just $97</span></span>',
  sub='<b>Up to an hour with Carson directly,</b> instead of competing with everyone else during Q&amp;A on the&nbsp;class.',
  kit_eyebrow='Your Implementation Call',kit_h2='What You Get',
  kit=[('01','Up To 60 Minutes','One-On-One On Zoom','Just you and Carson. Not a group&nbsp;call.'),
       ('02','Personalized','Built Around Your Ads','Carson helps you put what you learned in the class to work on your own ads and&nbsp;offer.'),
       ('03','Easy Booking','Pick Your Time Right After Checkout','The booking calendar opens on the next page as soon as you&nbsp;pay.')],
  cred='Carson has charged up to <b>$6,000 for 4 months of consulting.</b> This call is&nbsp;$97.',
  price='$97',note='You pick your time on the next page.',co_h2='Input Your Info Below &amp; Book Your Call',
  final_h2='Get Carson On Your Ads',final_p='Up to an hour, 1-on-1, focused on your ads and your offer. Just $97.')

CALURL='https://calendly.com/rapadcreatives/book-with-carson-implementation-call'
REPLAY_TY=dict(name='Replay Confirmed',title="You're In: Lifetime Replay",h1='You\'re In. <span class="goldtext">Your Replay Is Locked&nbsp;In.</span>',
  sub='Your receipt is on its way to your inbox.',
  body='''    <div class="tysteps">
      <div class="tystep"><span class="sn">Step 1</span><h3>Show Up Live If You Can</h3><p>The class is <b data-classday style="color:var(--pearl)">Tuesday</b> at 7:00 PM ET. Come live so you can ask your questions in the&nbsp;Q&amp;A.</p></div>
      <div class="tystep"><span class="sn">Step 2</span><h3>Watch For Your Replay Link</h3><p>We'll email it to you after the class ends. It's yours to keep, so come back to it&nbsp;anytime.</p></div>
      <div class="tystep"><span class="sn">Optional</span><h3>Want Carson's Help Putting It To Work?</h3><p>Get up to an hour 1-on-1 with Carson, focused on your own ads and offer, for&nbsp;$97.</p><a class="btn" href="https://rapads.co/call">Book A Call With Carson</a></div>
    </div>''')
CALL_TY=dict(name='Call Confirmed',title="You're In: Pick Your Call Time",h1='You\'re In. <span class="goldtext">Now Pick Your&nbsp;Time.</span>',
  sub='Choose a time below for your 1-on-1 implementation call with Carson. It\'s up to an hour on&nbsp;Zoom.',
  body=f'''    <div class="calbox"><iframe id="ra-cal" title="Book your call with Carson" src="{CALURL}?hide_gdpr_banner=1"></iframe></div>
    <p class="lead narrow" style="font-size:14px;margin-top:18px">Can't find a time that works? Email <a href="mailto:carson@rapads.co" style="color:var(--gold)">carson@rapads.co</a>.</p>
<script>
(function(){{var q=new URLSearchParams(location.search),p=new URLSearchParams({{hide_gdpr_banner:'1'}});
  var n=[q.get('first_name')||q.get('firstName'),q.get('last_name')||q.get('lastName')].filter(Boolean).join(' ')||q.get('name')||q.get('full_name');
  if(n)p.set('name',n); var e=q.get('email'); if(e)p.set('email',e);
  var f=document.getElementById('ra-cal'); if(f)f.src='{CALURL}?'+p.toString();
  window.addEventListener('message',function(ev){{if(ev.origin==='https://calendly.com'&&ev.data&&ev.data.event==='calendly.event_scheduled'){{var b=document.querySelector('.ram .hero .sub2');if(b)b.textContent="You're booked. Check your email for the Zoom link.";}}}});
}})();
</script>''')

SWAP="""<script>
/* Safety net: if this replay thank-you block is sitting on a /call page, swap in the call version. */
(function(){if(!/^\\/call/.test(location.pathname))return;var r=document.currentScript&&document.currentScript.closest('.ram-root');if(!r)return;r.style.visibility='hidden';
fetch('https://raw.githubusercontent.com/keepshiningmedia/rapads-pages/main/call-confirmed.html',{cache:'no-cache'}).then(function(x){return x.text();}).then(function(h){r.innerHTML=h;[].slice.call(r.querySelectorAll('script')).forEach(function(o){var n=document.createElement('script');n.text=o.text;o.parentNode.replaceChild(n,o);});r.style.visibility='';}).catch(function(){r.style.visibility='';});})();
</script>
"""
out={'replay.html':top(REPLAY),'replay-proof.html':proof(REPLAY),'call.html':top(CALL),'call-proof.html':proof(CALL),
     'replay-confirmed.html':SWAP+thanks(REPLAY_TY),'call-confirmed.html':thanks(CALL_TY)}
import re as _re
for k in list(out):
    v=out[k]
    for a in ['1-on-1','1-On-1']:
        v=v.replace('>'+a,'>'+a.replace('-','&#8209;')).replace(' '+a,' '+a.replace('-','&#8209;'))
    out[k]=v
for k,v in out.items():
    assert '\u2014' not in v and '\u2013' not in v, k
    open(R+k,'w',encoding='utf-8').write(v); print(k,len(v))
