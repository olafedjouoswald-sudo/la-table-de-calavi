s=open('new/index.html').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:70],s.count(a)); s=s.replace(a,b)
R("Des projets personnels et d'école, ajoutés au fur et à mesure de mon avancement.","Des réalisations concrètes, en ligne et prêtes à être testées : cliquez pour les découvrir.")
# vidéo : bouton sur le téléphone + contrôles après activation
R('<div class="phonev"><video id="rv"','<div class="phonev"><button type="button" class="vsnd" id="vsnd" aria-label="Activer le son">🔇</button><video id="rv"')
R('''snd.addEventListener('click', () => { rv.muted = !rv.muted; if (!rv.muted) { rv.currentTime = 0; rv.play().catch(()=>{}); } snd.textContent = rv.muted ? '🔊 Activer le son' : '🔇 Couper le son'; });''',
'''const vsnd = $('vsnd');
const toggleSound = () => {
  const on = rv.muted;
  rv.muted = !on; rv.volume = 1;
  if (on) { rv.removeAttribute('muted'); rv.controls = true; rv.currentTime = 0; }
  const pr = rv.play(); if (pr) pr.catch(() => { rv.controls = true; });
  snd.textContent = rv.muted ? '🔊 Activer le son' : '🔇 Couper le son';
  vsnd.textContent = rv.muted ? '🔇' : '🔊'; vsnd.setAttribute('aria-label', rv.muted ? 'Activer le son' : 'Couper le son');
};
snd.addEventListener('click', toggleSound);
vsnd.addEventListener('click', toggleSound);''')
CSS='''
/* === v5d === */
.phonev{position:relative}
.vsnd{position:absolute;z-index:2;top:26px;right:24px;width:46px;height:46px;border-radius:50%;border:0;background:rgba(255,255,255,.92);font-size:20px;cursor:pointer;box-shadow:0 8px 20px -6px rgba(0,0,0,.5)}
nav .logo i{background:linear-gradient(135deg,#2f4bff,#8b5cf6);color:#fff;box-shadow:0 6px 16px -6px rgba(79,70,229,.7)}
.hi b{background:linear-gradient(transparent 64%,rgba(139,92,246,.28) 64%)}
.contact{background:radial-gradient(45% 60% at 0% 0%,rgba(139,92,246,.18),transparent 70%),radial-gradient(45% 60% at 100% 100%,rgba(255,91,58,.16),transparent 70%),radial-gradient(40% 50% at 100% 0%,rgba(47,75,255,.12),transparent 70%),#faf8ff;color:var(--ink)}
.contact p{color:#4a4457}
.ways li{background:#fff;border:1px solid #ece7f2;box-shadow:0 10px 24px -18px rgba(23,19,31,.4)}
.ways li:nth-child(1){border-left:4px solid #25d366}.ways li:nth-child(2){border-left:4px solid #8b5cf6}
.ways b{color:#8a8396;font-weight:600;text-transform:uppercase;letter-spacing:.05em;font-size:12px}
.mini{border-color:#d9d2e6}
.contact form{border:1px solid #ece7f2;box-shadow:0 40px 80px -40px rgba(79,70,229,.45);border-radius:28px;position:relative;overflow:hidden}
.contact form::before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:linear-gradient(90deg,#ff5b3a,#8b5cf6,#2f4bff)}
.contact label{color:#3a3346;font-size:14px}
.contact input,.contact select,.contact textarea{background:#f6f4fa;border:1.5px solid transparent;border-radius:14px;transition:border-color .2s,background .2s,box-shadow .2s}
.contact input:hover,.contact select:hover,.contact textarea:hover{background:#f1eef8}
.contact input:focus,.contact select:focus,.contact textarea:focus{outline:none;background:#fff;border-color:#8b5cf6;box-shadow:0 0 0 4px rgba(139,92,246,.15)}
.contact form .btn.dark{background:linear-gradient(90deg,#ff5b3a,#8b5cf6);border:0;color:#fff;min-height:54px;box-shadow:0 14px 30px -12px rgba(139,92,246,.7)}
#out a{color:#6d28d9}
'''
R('</style>\n</head>',CSS+'</style>\n</head>')
open('new/index.html','w').write(s); print('ok')
