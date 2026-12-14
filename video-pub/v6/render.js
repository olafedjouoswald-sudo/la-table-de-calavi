const {chromium}=require('playwright');
const [a,bnd,step]=process.argv.slice(2).map(Number);const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8765/v6.html');await p.waitForFunction(()=>window.ready&&window.ready(),null,{timeout:60000});await p.evaluate(()=>document.fonts.ready);
for(let f=a;f<bnd;f+=step){await p.evaluate(t=>window.render(t),f/FPS);await p.screenshot({path:`frames/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();console.log('done',a);})();
