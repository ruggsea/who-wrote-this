const puppeteer = require('puppeteer-core');
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async () => {
  const b = await puppeteer.launch({executablePath:CHROME, headless:'new', args:['--no-sandbox','--disable-gpu']});
  const p = await b.newPage();
  await p.setViewport({width:1600,height:900});
  const srv = require('child_process').spawn('python3',['-m','http.server','8799'],{cwd:__dirname,stdio:'ignore'});
  await new Promise(r=>setTimeout(r,800));
  await p.goto('http://localhost:8799/index.html',{waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,600));
  const n = await p.evaluate(()=>Reveal.getTotalSlides());
  const out=[];
  for(let i=0;i<n;i++){
    await p.evaluate(i=>Reveal.slide(i), i);
    await new Promise(r=>setTimeout(r,120));
    const r = await p.evaluate(()=>{
      // make fragments visible so we audit the final state
      document.querySelectorAll('.fragment').forEach(f=>f.classList.add('visible'));
      const sec = Reveal.getCurrentSlide();
      const R = sec.getBoundingClientRect();
      const bad=[];
      sec.querySelectorAll('*').forEach(el=>{
        const s = getComputedStyle(el);
        if(s.display==='none'||s.visibility==='hidden') return;
        const q = el.getBoundingClientRect();
        if(q.width===0&&q.height===0) return;
        if(q.right > R.right+1.5 || q.bottom > R.bottom+1.5 || q.left < R.left-1.5 || q.top < R.top-1.5){
          bad.push(`${el.tagName.toLowerCase()}.${el.className||''} → r${Math.round(q.right-R.right)} b${Math.round(q.bottom-R.bottom)} l${Math.round(R.left-q.left)} t${Math.round(R.top-q.top)}`);
        }
      });
      const small=[];
      sec.querySelectorAll('p,li,div,span,h1,h2,h3,text,td,th').forEach(el=>{
        if(el.children.length) return;
        const t=(el.textContent||'').trim(); if(!t) return;
        const fs=parseFloat(getComputedStyle(el).fontSize);
        if(fs && fs<13) small.push(`${fs}px "${t.slice(0,40)}"`);
      });
      const words=(sec.innerText||'').trim().split(/\s+/).filter(Boolean).length;
      const h = sec.querySelector('h1,h2');
      return {bad:[...new Set(bad)].slice(0,8), small:[...new Set(small)].slice(0,6), words,
        head: h?h.textContent.trim().slice(0,70):'(none)', cls: sec.className};
    });
    out.push({i:i+1,...r});
  }
  for(const r of out){
    const flag = (r.bad.length||r.small.length||r.words>95)?'!!':'  ';
    console.log(`${flag} ${String(r.i).padStart(2)} [${r.words}w] ${r.head}`);
    r.bad.forEach(x=>console.log('      OVERFLOW',x));
    r.small.forEach(x=>console.log('      SMALL',x));
  }
  srv.kill(); await b.close();
})();
