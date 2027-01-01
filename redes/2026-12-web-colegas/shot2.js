const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of fs.readFileSync('list.txt','utf8').trim().split(' ')){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const over=await p.evaluate(()=>[...document.querySelectorAll('div')].some(d=>d.scrollHeight>d.clientHeight+2&&getComputedStyle(d).overflow!='hidden'&&d.style.bottom));if(over)console.log('OVERFLOW',n);
await p.screenshot({path:'out-'+n+'.jpg',type:'jpeg',quality:90});}
await b.close()})();
