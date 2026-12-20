const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of ['1-campana','2-carrusel-1','2-carrusel-2','2-carrusel-3','2-carrusel-4','2-carrusel-5','3-fecha']){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'out-'+n+'.jpg',type:'jpeg',quality:90});}
await b.close()})();
