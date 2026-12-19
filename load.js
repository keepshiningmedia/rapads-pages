/* RapAds page loader for any page in this repo. In a GHL Custom Code element:
   <script src="https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/load.js" data-page="replay"></script>
   data-page is the file name without .html (replay, replay-proof, call, call-proof, replay-confirmed, call-confirmed). */
(function(){
  var me=document.currentScript, page=(me&&me.getAttribute('data-page'))||'sales-page';
  /* Proof blocks follow the page they sit on, so a copied block still shows the right version. */
  if(/^(replay|call)-(proof|confirmed)$/.test(page)){page=(/^\/call/.test(location.pathname)?'call':'replay')+page.replace(/^(replay|call)/,'');}
  var R=document.createElement('div'); R.className='ram-root'; R.style.cssText='min-height:'+((me&&me.getAttribute('data-minh'))||'300px')+';background:#0B0B0C';
  if(me&&me.parentNode)me.parentNode.insertBefore(R,me); else document.body.appendChild(R);
  var SRC=['https://raw.githubusercontent.com/keepshiningmedia/rapads-pages/main/'+page+'.html',
           'https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/'+page+'.html'];
  function run(html){
    R.innerHTML=html; R.style.minHeight=''; R.style.background='';
    [].slice.call(R.querySelectorAll('script')).forEach(function(o){
      var n=document.createElement('script');
      for(var k=0;k<o.attributes.length;k++)n.setAttribute(o.attributes[k].name,o.attributes[k].value);
      n.text=o.text; o.parentNode.replaceChild(n,o);
    });
  }
  function get(i){
    if(i>=SRC.length)return;
    fetch(SRC[i],{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(run).catch(function(){get(i+1);});
  }
  get(0);
})();
