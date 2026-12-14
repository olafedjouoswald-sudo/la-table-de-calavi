s=open('base.html').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:60],s.count(a))
    s=s.replace(a,b)
R("family=Inter+Tight:wght@500;600;700;800;900","family=Inter+Tight:wght@500;600;700;800;900&family=JetBrains+Mono:wght@500")
R(".kicker{font:700 34px/1 'Inter Tight';letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.75)}",
  ".kicker{font:500 32px/1 'JetBrains Mono';letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.72);display:inline-flex;align-items:center}\n.kicker::after{content:'';width:90px;height:2px;background:rgba(255,255,255,.22);margin-left:26px}\n.netc{position:absolute;inset:0;width:1080px;height:1920px}\n.view{position:relative;overflow:hidden;background:#0d0b12}")
R(".kicker b{color:var(--coral);font-weight:800;margin-right:14px}",".kicker b{color:var(--coral);font-weight:500;margin-right:22px}")
# B : réseau + nouveau texte
R('<div class="grid"></div>\n <div class="mono" id="logo"','<div class="grid"></div><canvas class="netc" id="bnet" width="1080" height="1920"></canvas>\n <div class="mono" id="logo"')
R('<span class="bold" style="font-size:74px;letter-spacing:-1px">Création digitale</span>','<span class="bold" style="font-size:70px;letter-spacing:-1px">Développeur &amp; créateur</span>')
R('<span class="serif coral" style="font-size:108px">avec l\'IA</span>','<span class="serif coral" style="font-size:108px">propulsé par l\'IA</span>')
# kickers
for a,b in [('<b>01</b>Sites web','<b>01</b>Sites web'),('<b>03</b>Vidéos pub IA · service phare','<b>03</b>Vidéos pub IA')]:
    R(a,b)
# scène P
P='''<!-- P portfolio -->
<section class="sc" id="p">
 <div class="glow" style="width:900px;height:900px;left:300px;top:900px;background:var(--coral);opacity:.4"></div>
 <div class="glow" style="width:700px;height:700px;left:-260px;top:1350px;background:#3d4bff;opacity:.35"></div>
 <div class="grid"></div><canvas class="netc" id="pnet" width="1080" height="1920"></canvas>
 <div class="tx" style="top:210px">
  <div class="ln" data-at=".0"><span class="kicker"><b>00</b>Portfolio</span></div>
  <div style="height:34px"></div>
  <div class="ln" data-at=".08"><span class="bold" style="font-size:118px">Tout mon</span></div>
  <div class="ln" data-at=".16"><span class="bold" style="font-size:118px">travail,</span></div>
  <div class="ln" data-at=".24"><span class="serif coral" style="font-size:136px">en un seul lien.</span></div>
 </div>
 <div class="stage" style="top:860px;height:1060px"><div class="rig" id="prig">
  <div class="browser" id="pbr" style="left:10px;top:60px;width:960px;background:#0d0b12"><div class="bar" style="background:#1b1724"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><span style="background:#0d0b12;color:#a39cb0">josmerry · portfolio</span></div><div class="view" style="height:600px"><img id="pds" src="v6/pf-dstrip.jpg" style="width:100%;display:block"></div></div>
  <div class="phone" id="pph" style="left:650px;top:250px;width:380px;height:780px"><div class="scr"><div class="isl"></div><img id="pms" src="v6/pf-mstrip.jpg" style="width:100%;display:block"></div></div>
  <div class="chip" id="pc1" style="left:30px;top:640px"><span class="ico" style="background:#fff1eb"><svg viewBox="0 0 24 24" fill="none" stroke="#ff5b3a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg></span><div>7 services<small>vidéos, sites, dashboards…</small></div></div>
  <div class="chip" id="pc2" style="left:110px;top:830px"><span class="ico" style="background:#ecfdf3"><svg viewBox="0 0 24 24" fill="none" stroke="#16a34a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg></span><div>Projets réels<small>en ligne, à tester</small></div></div>
  <div class="chip" id="pc3" style="left:560px;top:-30px"><span class="dot"></span><div>Disponible<small>réponse dans la journée</small></div></div>
 </div></div>
</section>

<!-- C sites -->'''
R('<!-- C sites -->',P)
# timeline
R(""" {id:'b',t0:3.5,t1:6.0,tr:'zoom'},
 {id:'c',t0:6.0,t1:11.0,tr:'push'},
 {id:'d',t0:11.0,t1:16.5,tr:'push'},
 {id:'e',t0:16.5,t1:22.0,tr:'push'},
 {id:'f',t0:22.0,t1:26.0,tr:'cut'},
 {id:'g',t0:26.0,t1:29.5,tr:'circle'},
 {id:'h',t0:29.5,t1:36.0,tr:null}];""",""" {id:'b',t0:3.5,t1:6.0,tr:'zoom'},
 {id:'p',t0:6.0,t1:10.5,tr:'push'},
 {id:'c',t0:10.5,t1:15.0,tr:'push'},
 {id:'d',t0:15.0,t1:19.5,tr:'push'},
 {id:'e',t0:19.5,t1:24.5,tr:'push'},
 {id:'f',t0:24.5,t1:28.5,tr:'cut'},
 {id:'g',t0:28.5,t1:31.5,tr:'circle'},
 {id:'h',t0:31.5,t1:38.0,tr:null}];""")
# réseau
NET='''// réseau de neurones (comme le portfolio), déterministe
const NP=(()=>{let sd=11;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};return Array.from({length:46},()=>({x:r()*1080,y:r()*1920,ax:30+r()*60,ay:30+r()*60,ph:r()*6.28,sp:.2+r()*.35,c:r()<.16}));})();
function net(cv,t,a=1){const x=cv.getContext('2d');x.clearRect(0,0,1080,1920);const P=NP.map(p=>({x:p.x+Math.sin(t*p.sp+p.ph)*p.ax,y:p.y+Math.cos(t*p.sp*.8+p.ph)*p.ay,c:p.c}));
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const d=Math.hypot(P[i].x-P[j].x,P[i].y-P[j].y);if(d<300){x.strokeStyle=`rgba(143,160,255,${(1-d/300)*.28*a})`;x.lineWidth=2;x.beginPath();x.moveTo(P[i].x,P[i].y);x.lineTo(P[j].x,P[j].y);x.stroke();}}
 for(const p of P){x.fillStyle=p.c?`rgba(255,91,58,${a})`:`rgba(201,194,212,${.6*a})`;x.beginPath();x.arc(p.x,p.y,p.c?6:4,0,7);x.fill();}}
// lettres du logo'''
R('// lettres du logo',NET)
R(" b(lt){const p=prog(lt,.1,.8);"," b(lt){net($('bnet'),lt+3.5,.8);const p=prog(lt,.1,.8);")
PD=''' p(lt,_,d){net($('pnet'),lt+6,.7);lines(this,lt);const r=$('prig');const p=oE(prog(lt,.0,1.0));
  r.style.transform=`translateY(${(1-p)*700}px) rotateX(${lerp(10,6,lt/d)}deg) rotateY(${lerp(28,12,io(lt/d))}deg) rotateZ(${lerp(-3,0,lt/d)}deg)`;
  $('pbr').style.transform='translateZ(-120px)';$('pph').style.transform=`translateZ(150px) translateY(${bob(lt,0,8)}px)`;
  const sd=io(prog(lt,1.2,4.2));$('pds').style.transform=`translateY(${-sd*3050}px)`;
  const sm=io(prog(lt,1.0,2.0))*.35+io(prog(lt,2.4,4.2))*.65;$('pms').style.transform=`translateY(${-sm*3400}px)`;
  pop($('pc3'),lt,1.4,{z:260,y:60,post:` translateY(${bob(lt,1)}px)`});pop($('pc1'),lt,2.1,{z:300,y:60,post:` translateY(${bob(lt,2)}px)`});pop($('pc2'),lt,2.8,{z:320,y:60,post:` translateY(${bob(lt,3)}px)`});},
 c(lt,_,d){'''
R(" c(lt,_,d){",PD)
R("io(prog(lt,2.9,4.6))*0.72","io(prog(lt,2.8,4.3))*0.72")
R("const hud=$('hud');const hv=prog(t,6.2,6.7)*(1-prog(t,25.7,26.0));","const hud=$('hud');const hv=prog(t,10.7,11.2)*(1-prog(t,28.2,28.5));")
R("const idx=t<11?1:t<16.5?2:t<22?3:4;$('hudn').textContent='0'+idx+' / 04';$('hudb').style.width=(prog(t,6,26)*100)+'%';",
  "const idx=t<15?1:t<19.5?2:t<24.5?3:4;$('hudn').textContent='0'+idx+' / 04';$('hudb').style.width=(prog(t,10.5,28.5)*100)+'%';")
R("$('flash').style.opacity=(t>=26&&t<26.12)?.5*(1-prog(t,26,26.12)):0;","$('flash').style.opacity=(t>=28.5&&t<28.62)?.5*(1-prog(t,28.5,28.62)):0;")
# H : réseau + pill
R('<div class="glow" style="width:700px;height:700px;left:500px;top:1400px;background:#25d366;opacity:.18"></div>\n <div class="grid"></div>','<div class="glow" style="width:700px;height:700px;left:500px;top:1400px;background:#25d366;opacity:.18"></div>\n <div class="grid"></div><canvas class="netc" id="hnet" width="1080" height="1920"></canvas>')
R("<i></i>Vidéos pub · Sites web · Dashboards · Chatbots</div>","<i></i>Portfolio · Vidéos pub · Sites web · Chatbots</div>")
R(" h(lt){lines(this,lt);"," h(lt){net($('hnet'),lt+31.5,.55);lines(this,lt);")
open('v6.html','w').write(s)
print('ok')
