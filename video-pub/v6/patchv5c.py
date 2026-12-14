import re
s=open('old.html').read()
L=s.split('\n')
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:70],s.count(a)); s=s.replace(a,b)
# --- projets
start=s.index('const PROJECTS = [');end=s.index('];',start)+2
s=s[:start]+'''const PROJECTS = [
  {title:"Site vitrine pour un restaurant", cat:"Site web", desc:"Menu, horaires et adresse, avec panier et commande envoyée directement sur le WhatsApp du restaurant.", img:"img/resto.jpg", link:"https://la-table-de-calavi.vercel.app/"},
  {title:"Tableau de bord de ventes — Électro Calavi", cat:"Tableau de bord · Données", desc:"Le suivi des ventes d'une enseigne de 3 boutiques : chiffre d'affaires, marge, objectifs, meilleures ventes, alertes de stock et graphiques interactifs.", img:"img/dash.jpg", link:"https://electro-calavi.vercel.app"},
  {title:"Plateforme de révision TOEIC", cat:"Plateforme web · IA", desc:"Une plateforme pour s'entraîner au TOEIC : exercices par partie, corrections expliquées et suivi des progrès.", thumb:"toeic", link:""}
];
// Petits travaux réalisés en cours, cités sans carte
const LABS = ["Reconnaissance des doigts par webcam (Python, vision par ordinateur)", "Reconnaissance d'images de fleurs d'iris (machine learning)"];'''+s[end:]
R('''$('pgrid').innerHTML = PROJECTS.filter(p => !p.hidden).map(p => `<article class="pc"><div class="th"><svg class="tb" viewBox="0 0 320 180" aria-hidden="true">${THUMB[p.thumb]||THUMB.video}</svg></div>''',
  '''$('pgrid').innerHTML = PROJECTS.filter(p => !p.hidden).map(p => `<article class="pc"><div class="th">${p.img?`<img class="tb" src="${esc(p.img)}" alt="" loading="lazy">`:`<svg class="tb" viewBox="0 0 320 180" aria-hidden="true">${THUMB[p.thumb]||THUMB.video}</svg>`}</div>''')
R('''${p.link?`<a class="go" href="${esc(p.link)}">Voir le projet →</a>`:''}''','''${p.link?`<a class="go" href="${esc(p.link)}" target="_blank" rel="noopener">Voir le projet →</a>`:'<span class="go off">Lien bientôt disponible</span>'}''')
R('''document.querySelectorAll('.go[href$=".mp4"]')''','''$('labs').innerHTML = '<b>Aussi réalisés en cours :</b>' + LABS.map(t => `<span>${esc(t)}</span>`).join('');
document.querySelectorAll('.go[href$=".mp4"]')''')
R('''<div class="pgrid" id="pgrid"></div>''','''<div class="pgrid" id="pgrid"></div>
  <p class="labs" id="labs"></p>''')
# --- services colorés
R('''$('svcgrid').innerHTML = SERVICES.map(s =>
  `<article class="s${s.main?' main':''}">''','''const SC = ['#ff5b3a','#8b5cf6','#2f4bff','#10b981','#f59e0b','#ec4899','#0ea5e9'];
$('svcgrid').innerHTML = SERVICES.map((s,i) =>
  `<article class="s${s.main?' main':''}" style="--c:${SC[i%SC.length]}">''')
# --- compétences colorées
R('''$('chips').innerHTML = SKILLS.map(t => `<span>${t}</span>`).join('')''','''const KC = ['#3b82f6','#ff5b3a','#8b5cf6','#10b981','#f59e0b','#0ea5e9'];
$('chips').innerHTML = SKILLS.map((t,i) => `<span style="--c:${KC[i%KC.length]}">${t}</span>`).join('')''')
# --- réseau plus lumineux sur fond clair
R("rgba(143,160,255,${(1-d/130)*.28})","rgba(47,75,255,${(1-d/130)*.2})")
R("'rgba(201,194,212,.7)'","'rgba(47,75,255,.4)'")
# --- illustration claire
R('<g fill="none" stroke="#3a3148" stroke-width="3" stroke-linecap="round" id="tr">','<g fill="none" stroke="#d9d2e6" stroke-width="3" stroke-linecap="round" id="tr">')
s=s.replace('rx="14" fill="#221c2c" stroke="#3a3148"/>','rx="14" fill="#fff" stroke="#e4dfe9"/>')
s=re.sub(r'(<g transform="translate\((?:20|340) (?:60|362)\)">.*?)<text x="46" y="34" fill="#fff">',lambda m:m.group(1)+'<text x="46" y="34" fill="#17131f">',s)
R('''toeic:'<rect width="320" height="180" fill="#1c1724"/>''','''toeic:'<rect width="320" height="180" fill="#e9edff"/>''')
# --- nav : lien vidéo
R('<a href="#services">Services</a>','<a href="#services">Services</a><a href="#video">Vidéo</a>')
# --- section vidéo
R('<section class="skills band" id="competences">','''<section class="reel band" id="video"><div class="in">
  <div>
    <span class="kick">Ma dernière réalisation</span>
    <h2>Une vidéo pub, réalisée de A à Z</h2>
    <p class="lead">Format vertical pour TikTok, Instagram et WhatsApp : script, animation, musique et montage. Voici exactement le rendu que je livre.</p>
    <ul class="ticks"><li>38 secondes, format 9:16</li><li>Couleurs et logo de votre marque</li><li>Prête à publier sur vos réseaux</li></ul>
    <button class="btn fill" type="button" id="snd">🔊 Activer le son</button>
  </div>
  <div class="phonev"><video id="rv" src="video/pub.mp4" muted loop playsinline preload="metadata" poster="img/reel.jpg"></video></div>
</div></section>

<section class="skills band" id="competences">''')
R('''$('fs').innerHTML''','''const rv = $('rv'), snd = $('snd');
if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) rv.play().catch(()=>{}); else rv.pause(); }), {threshold:.35}).observe(rv);
snd.addEventListener('click', () => { rv.muted = !rv.muted; if (!rv.muted) { rv.currentTime = 0; rv.play().catch(()=>{}); } snd.textContent = rv.muted ? '🔊 Activer le son' : '🔇 Couper le son'; });

$('fs').innerHTML''')
# --- CSS clair et coloré
CSS='''
/* === v5 : plus clair, plus coloré === */
:root,:root[data-theme=dark],:root[data-theme=light]{color-scheme:light;--bg:#fff;--tx:#17131f;--mut:#5b5566;--card:#f6f3f8;--line:#e4dfe9;--acc:#2f4bff}
nav{background:rgba(255,255,255,.86);color:var(--ink);border-bottom:1px solid #ece7f2;backdrop-filter:blur(12px)}
nav .links a{color:#5b5566}nav .links a:hover,nav .links a.on{color:var(--ink)}
.hero{background:radial-gradient(55% 65% at 88% 18%,rgba(255,91,58,.20),transparent 62%),radial-gradient(50% 60% at 8% 92%,rgba(47,75,255,.16),transparent 62%),linear-gradient(160deg,#fffaf6,#f5f2ff);color:var(--ink)}
.hero::before{background-image:linear-gradient(rgba(23,19,31,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(23,19,31,.06) 1px,transparent 1px);opacity:1}
.hero .pill{background:#fff;border-color:#e4dfe9;color:#5b5566;box-shadow:0 6px 18px -10px rgba(23,19,31,.25)}
.hi{color:#5b5566}.hi b{color:var(--ink)}
.hero p{color:#4a4457}.hero .facts{color:#5b5566}.hero .facts b{color:var(--ink)}
.svc{background:radial-gradient(40% 50% at 100% 0%,rgba(139,92,246,.10),transparent 70%),radial-gradient(40% 50% at 0% 100%,rgba(255,91,58,.10),transparent 70%),#fbf9fe;color:var(--ink)}
.svc .lead{color:var(--mut)}
.s{background:linear-gradient(160deg,color-mix(in srgb,var(--c) 13%,#fff),#fff 58%);border:1px solid color-mix(in srgb,var(--c) 22%,#fff);box-shadow:0 14px 34px -22px color-mix(in srgb,var(--c) 70%,#000)}
.s:hover{border-color:var(--c);box-shadow:0 22px 44px -20px color-mix(in srgb,var(--c) 75%,#000)}
.s .ic{background:var(--c);color:#fff;box-shadow:0 8px 18px -8px var(--c)}
.s p{color:#5b5566}.s .lvl{color:color-mix(in srgb,var(--c) 80%,#000)}
.s.main{background:linear-gradient(160deg,color-mix(in srgb,var(--c) 16%,#fff),#fff 60%);border:2px solid var(--c)}
.s.main .lvl{border-color:var(--c);color:#fff;background:var(--c)}
.skills{background:linear-gradient(180deg,#fff,#f4f7ff)}
.chips span{background:#fff;border-color:color-mix(in srgb,var(--c,#ff5b3a) 25%,#fff);box-shadow:0 8px 20px -16px rgba(23,19,31,.35)}
.chips span::before{background:var(--c,#ff5b3a);width:10px;height:10px;border-radius:3px}
.chips span:hover{border-color:var(--c,#ff5b3a)}
.proj{background:linear-gradient(180deg,#f6f3f8,#fff6f2)}
.pc{box-shadow:0 18px 40px -28px rgba(23,19,31,.45);border-color:#ece7f2}
.pc .th img.tb{width:100%;height:100%;object-fit:cover;object-position:top;display:block;transition:transform .4s}
.pc:hover .th img.tb{transform:scale(1.05)}
.pc .th{background:#eef0f7}
.go.off{color:var(--mut);font-weight:500;font-size:14px}
.labs{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;margin:26px 0 0;max-width:none;font-size:14.5px;color:var(--mut)}
.labs b{color:var(--tx);font-weight:600;margin-right:4px}
.labs span{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px}
.reel{background:radial-gradient(45% 60% at 85% 50%,rgba(255,91,58,.22),transparent 70%),radial-gradient(40% 60% at 10% 20%,rgba(139,92,246,.14),transparent 70%),#fffaf7}
.reel .in{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(28px,5vw,72px);align-items:center}
.kick{display:inline-block;font-weight:600;font-size:14px;color:var(--coral);background:rgba(255,91,58,.1);padding:6px 14px;border-radius:999px;margin-bottom:14px}
.ticks{list-style:none;padding:0;margin:20px 0 26px;display:grid;gap:10px}
.ticks li{display:flex;gap:10px;align-items:center;font-weight:500}
.ticks li::before{content:"✓";width:24px;height:24px;border-radius:50%;background:var(--coral);color:#fff;display:grid;place-items:center;font-size:13px;flex:none}
.phonev{justify-self:center;width:min(330px,80vw);aspect-ratio:9/19;border-radius:44px;padding:11px;background:#17131f;box-shadow:0 40px 80px -30px rgba(23,19,31,.6),inset 0 0 0 2px #3a3148;transform:rotate(-3deg)}
.phonev video{width:100%;height:100%;object-fit:cover;border-radius:34px;display:block;background:#000}
@media(max-width:820px){.reel .in{grid-template-columns:1fr}.phonev{transform:none}}
footer{background:#f6f3f8;color:#5b5566;border-top:1px solid #ece7f2}
#top-btn{background:#fff;color:var(--ink)}
'''
R('</style>\n</head>',CSS+'</style>\n</head>')
open('v5c.html','w').write(s)
print('ok')
