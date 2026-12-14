const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/v6.html');await p.waitForFunction(()=>window.ready&&window.ready(),null,{timeout:60000});await p.evaluate(()=>document.fonts.ready);
for(const t of process.argv.slice(2)){await p.evaluate(t=>window.render(t),+t);await p.screenshot({path:`/tmp/st-${t}.jpg`,type:'jpeg',quality:60});}
await b.close();})();
