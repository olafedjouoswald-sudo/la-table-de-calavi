const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const mk=async(o)=>{const c=await b.newContext({...o,reducedMotion:'reduce',timezoneId:'Africa/Porto-Novo'});await c.clock.setFixedTime(new Date('2026-12-14T13:30:00+01:00'));return c;};
 // resto mobile full page
 let c=await mk({viewport:{width:390,height:844},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});
 let p=await c.newPage();await p.goto('http://localhost:8765/resto/');await p.waitForTimeout(2500);
 await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}scrollTo(0,0);document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);if(s.opacity==='0'&&e.className&&/reveal|fade|anim|in/.test(e.className))e.style.opacity=1});});
 await p.waitForTimeout(1500);
 await p.screenshot({path:'www/v5/resto-m.jpg',fullPage:true,type:'jpeg',quality:88});
 console.log('resto h',await p.evaluate(()=>document.body.scrollHeight));
 await c.close();
 // resto desktop top
 c=await mk({viewport:{width:1440,height:900},deviceScaleFactor:1.5});p=await c.newPage();await p.goto('http://localhost:8765/resto/');await p.waitForTimeout(2500);
 await p.screenshot({path:'www/v5/resto-d.jpg',type:'jpeg',quality:88});await c.close();
 // dashboard desktop
 c=await mk({viewport:{width:1440,height:900},deviceScaleFactor:1.5});p=await c.newPage();await p.goto('http://localhost:8765/dash/');await p.waitForTimeout(3500);
 await p.screenshot({path:'www/v5/dash-d.jpg',type:'jpeg',quality:88});
 await p.screenshot({path:'www/v5/dash-full.jpg',fullPage:true,type:'jpeg',quality:88});
 const cards=await p.$$('.card');let i=0;for(const el of cards){await el.screenshot({path:`www/v5/card${i}.png`});i++;}
 console.log('cards',i);
 await c.close();await b.close();})();
