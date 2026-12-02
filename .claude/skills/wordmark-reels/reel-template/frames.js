// usage: node frames.js <outdir> [fps] [onlyTimesCSV]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [out,fps='30',only]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file://'+path.resolve(process.env.REEL||'reel.html'));await p.waitForTimeout(300);
const total=await p.evaluate(()=>TOTAL);const n=Math.round(total*fps);
const times=only?only.split(',').map(Number):null;
for(let i=0;i<n;i++){const t=i/fps;await p.evaluate(t=>render(t),t);
  if(times){ if(times.some(x=>Math.abs(x-t)<0.5/fps)) await p.screenshot({path:`${out}/t${t.toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:80}); }
  else await p.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95});}
if(errs.length)console.log('ERR',errs.slice(0,5).join('\n'));await b.close();console.log('done',n)})();
