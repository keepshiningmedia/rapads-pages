/* RapAds sales page loader. Each GHL sales page (ig, yt, fb, ads, tt, li) has one line:
   <script src="https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/loader.js"></script>
   This pulls sales-page.html from GitHub and runs it, so edits happen in this repo. */
(function(){
  var me=document.currentScript;
  var R=document.createElement('div'); R.id='ram-root'; R.style.cssText='min-height:100vh;background:#0B0B0C';
  if(me&&me.parentNode)me.parentNode.insertBefore(R,me); else document.body.appendChild(R);
  var SRC=['https://raw.githubusercontent.com/keepshiningmedia/rapads-pages/main/sales-page.html',
           'https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/sales-page.html'];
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
