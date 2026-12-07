const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
const fps=30,dur=await p.evaluate(()=>DUR);const only=process.argv[3];
if(only){for(const t of only.split(',')){await p.evaluate(x=>render(x),+t);await p.screenshot({path:`prev-${t}.png`});}await b.close();return;}
for(let f=0;f<Math.round(dur*fps);f++){await p.evaluate(x=>render(x),f/fps);await p.screenshot({path:`fr/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
