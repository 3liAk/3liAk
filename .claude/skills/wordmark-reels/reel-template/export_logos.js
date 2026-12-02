const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('reel4.html'));await p.waitForTimeout(300);
for(let i=0;i<765;i++) await p.evaluate(t=>render(t),i/30); // run once so all state is set
const names=['undo','harub','focus','hurriya'];
for(let i=0;i<4;i++){
  const svg=await p.evaluate(i=>{const [fn,sp]=SCN[i]; const c=document.getElementById('c');
    c.innerHTML=`<g id="L">${fn(sp.t0+4.9)}</g>`; const bb=document.getElementById('L').getBBox(); const m=40;
    const vb=[bb.x-m,bb.y-m,bb.width+2*m,bb.height+2*m];
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb.join(' ')}" width="${Math.round(vb[2])}" height="${Math.round(vb[3])}">${document.getElementById('L').innerHTML.replace(/<rect width="1080" height="1920"[^>]*><\/rect>/,'')}</svg>`;},i);
  fs.writeFileSync(`logos/${names[i]}.svg`,svg);
  const q=await b.newPage({deviceScaleFactor:3});await q.setContent(`<html><body style="margin:0;background:#fff">${svg}</body></html>`);
  const el=await q.$('svg');await el.screenshot({path:`logos/${names[i]}.png`,omitBackground:false});await q.close();
}
await b.close();console.log('ok')})();
