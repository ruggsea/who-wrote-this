const puppeteer=require('puppeteer-core');
(async()=>{
const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--no-sandbox']});
const pg=await b.newPage(); await pg.setViewport({width:1600,height:900});
const srv=require('child_process').spawn('python3',['-m','http.server','8796'],{cwd:process.cwd(),stdio:'ignore'});
await new Promise(r=>setTimeout(r,800));
await pg.goto('http://localhost:8796/index.html',{waitUntil:'networkidle0'});
await new Promise(r=>setTimeout(r,500));
const n=await pg.evaluate(()=>Reveal.getTotalSlides());
for(let i=0;i<n;i++){
  await pg.evaluate(i=>Reveal.slide(i),i); await new Promise(r=>setTimeout(r,90));
  const r=await pg.evaluate(()=>{
    document.querySelectorAll('.fragment').forEach(f=>f.classList.add('visible'));
    const sec=Reveal.getCurrentSlide(); const R=sec.getBoundingClientRect();
    const out=[];
    // 1. text clipped inside its own box
    sec.querySelectorAll('div,p,h1,h2,h3,li,span,pre').forEach(el=>{
      if(el.children.length && !['PRE','DIV'].includes(el.tagName)) return;
      const cs=getComputedStyle(el);
      if(cs.overflow==='hidden' && (el.scrollHeight>el.clientHeight+3||el.scrollWidth>el.clientWidth+3))
        out.push('CLIP '+el.tagName+'.'+(el.className||'')+' '+Math.round(el.scrollHeight-el.clientHeight)+'px "'+(el.textContent||'').trim().slice(0,30)+'"');
    });
    // 2. elements escaping the section
    sec.querySelectorAll('*').forEach(el=>{
      const q=el.getBoundingClientRect(); if(!q.width&&!q.height) return;
      if(q.bottom>R.bottom+2||q.top<R.top-2||q.right>R.right+2||q.left<R.left-2)
        out.push('ESCAPE '+el.tagName+'.'+(el.className||'').toString().slice(0,24));
    });
    // 3. uneven cards in a row
    sec.querySelectorAll('.two,.fam,.scen,.stats').forEach(g=>{
      const kids=[...g.children].filter(k=>k.getBoundingClientRect().height>0);
      const hs=kids.map(k=>Math.round(k.getBoundingClientRect().height));
      if(hs.length>1 && Math.max(...hs)-Math.min(...hs)>60) out.push('UNEVEN '+g.className+' '+hs.join('/'));
    });
    return [...new Set(out)];
  });
  if(r.length) console.log('--- slide '+(i+1)+'\n  '+r.join('\n  '));
}
srv.kill(); await b.close();})();
