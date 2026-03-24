#!/usr/bin/env python3
# 从当前 nebula canvas 版本切换回 CSS 太阳系公转动画版本

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ── 1. 替换 canvas 为 orbit 容器 ──────────────────────────
if '<canvas id="cosmos-canvas"></canvas>' in html:
    html = html.replace(
        '    <canvas id="cosmos-canvas"></canvas>',
        '    <canvas id="cvStarCanvas"></canvas>\n    <div id="cvOrbitContainer"></div>',
        1
    )
    print('  replaced canvas with orbit container')

# ── 2. 注入 CSS orbit 动画样式（到第二个 </style> 前）──────
NEW_CSS = r"""
    /* ── CSS 太阳系公转动画 ─────────────────────────────────────── */
    #cvOrbitContainer {
      position: absolute; inset: 0; overflow: hidden;
    }
    #cvStarCanvas {
      position: absolute; inset: 0; pointer-events: none;
    }
    .cv-system {
      position: absolute;
      transform: translate(-50%, -50%);
      pointer-events: none;
    }
    .cv-orbit-ring {
      position: absolute;
      border-radius: 50%;
      border: 0.4px dashed rgba(255,255,255,0.09);
      transform: translate(-50%, -50%);
      top: 50%; left: 50%;
      pointer-events: none;
    }
    .cv-sun {
      position: absolute;
      top: 50%; left: 50%;
      transform: translate(-50%, -50%);
      border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      color: rgba(255,255,255,0.92);
      font-weight: 600; text-align: center; line-height: 1.2;
      cursor: pointer; z-index: 2;
      transition: transform 0.2s;
      pointer-events: all;
    }
    .cv-sun:hover { transform: translate(-50%,-50%) scale(1.14) !important; }
    .cv-sun::before {
      content: '';
      position: absolute; inset: -60%;
      border-radius: 50%;
      background: radial-gradient(circle, var(--cv-glow) 0%, transparent 70%);
      pointer-events: none;
      animation: cvPulse 4s ease-in-out infinite;
    }
    @keyframes cvPulse {
      0%, 100% { opacity: 0.45; transform: scale(1); }
      50%       { opacity: 0.88; transform: scale(1.16); }
    }
    .cv-arm {
      position: absolute;
      top: 50%; left: 50%;
      height: 0;
      transform-origin: 0 0;
      animation: cvOrbitSpin linear infinite;
      animation-duration: var(--cv-dur);
      animation-delay: var(--cv-delay);
      pointer-events: none;
    }
    @keyframes cvOrbitSpin {
      from { transform: rotate(var(--cv-start)); }
      to   { transform: rotate(calc(var(--cv-start) + 360deg)); }
    }
    .cv-planet {
      position: absolute;
      right: 0; top: 50%;
      transform: translate(50%, -50%);
      border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      color: rgba(255,255,255,0.88);
      font-weight: 600; text-align: center;
      cursor: pointer;
      animation: cvCounterSpin linear infinite;
      animation-duration: var(--cv-dur);
      animation-delay: var(--cv-delay);
      transition: box-shadow 0.15s;
      pointer-events: all;
      will-change: transform;
    }
    .cv-planet::before {
      content: '';
      position: absolute; inset: -55%;
      border-radius: 50%;
      background: radial-gradient(circle, var(--cv-glow) 0%, transparent 65%);
      pointer-events: none;
      opacity: 0.35;
    }
    @keyframes cvCounterSpin {
      from { transform: translate(50%,-50%) rotate(calc(0deg - var(--cv-start))); }
      to   { transform: translate(50%,-50%) rotate(calc(-360deg - var(--cv-start))); }
    }
    .cv-planet:hover { z-index: 10; }
    .cv-planet.selected { z-index: 11; outline: 2px solid rgba(255,255,255,.4); }
    /* ─────────────────────────────────────────────────────────── */
"""

# 找第二个 </style>，注入前
first = html.index('</style>')
second = html.index('</style>', first + 1)
html = html[:second] + NEW_CSS + html[second:]
print('  injected orbit CSS')

# ── 3. 替换 JS 主体 ────────────────────────────────────────
OLD_JS_START = '// ── 自由漂浮星云（Canvas 版） ────────────────────────────────────────────────'
OLD_JS_END   = '\n\n// ── 卡片 ─────────────────────────────────────────────────'

NEW_CANVAS_JS = r"""// ── CSS 太阳系动画（DOM版） ──────────────────────────────────────────────────

// 星空背景（一次性绘制）
function cvDrawStars() {
  const sc = document.getElementById('cvStarCanvas');
  if (!sc) return;
  sc.width  = sc.offsetWidth  || window.innerWidth;
  sc.height = sc.offsetHeight || window.innerHeight;
  const ctx = sc.getContext('2d');
  ctx.clearRect(0, 0, sc.width, sc.height);
  for (let i = 0; i < 280; i++) {
    const x = Math.random() * sc.width;
    const y = Math.random() * sc.height;
    const r = Math.random() * 1.1 + 0.15;
    const a = Math.random() * 0.50 + 0.07;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(255,255,255,${a.toFixed(2)})`;
    ctx.fill();
  }
}

// 构建 CSS 太阳系 DOM
function cvBuildOrbit(games) {
  const container = document.getElementById('cvOrbitContainer');
  if (!container) return;
  container.innerHTML = '';

  const W = container.offsetWidth  || window.innerWidth;
  const H = container.offsetHeight || window.innerHeight;

  const groups = {};
  games.forEach(g => { if (!groups[g.cat]) groups[g.cat]=[]; groups[g.cat].push(g); });
  const catKeys = Object.keys(groups);

  const clusterR = Math.min(W, H) * 0.42;
  const cx = W / 2, cy = H / 2;

  catKeys.forEach((cat, ci) => {
    const sunAngle = (ci / catKeys.length) * Math.PI * 2 - Math.PI / 2;
    const scx = cx + clusterR * Math.cos(sunAngle);
    const scy = cy + clusterR * Math.sin(sunAngle);
    const col   = CAT_COLORS[cat]  || '#888';
    const label = CAT_LABELS[cat]  || cat;
    const members = groups[cat];

    const sysdiv = document.createElement('div');
    sysdiv.className = 'cv-system';
    sysdiv.style.cssText = `left:${scx}px;top:${scy}px;width:0;height:0;`;
    sysdiv.dataset.cat = cat;

    const layers = [];
    members.forEach((g, mi) => {
      const li = Math.floor(mi / 4);
      if (!layers[li]) layers[li] = [];
      layers[li].push(g);
    });

    const orbitsDrawn = new Set();
    layers.forEach((lm, li) => {
      lm.forEach((g, mi) => {
        const baseR = 54 + li * 40;
        const orb = baseR + (mi % 2) * 10;
        if (!orbitsDrawn.has(orb)) {
          orbitsDrawn.add(orb);
          const ring = document.createElement('div');
          ring.className = 'cv-orbit-ring';
          const d = orb * 2;
          ring.style.cssText = `width:${d}px;height:${d}px;margin-left:${-orb}px;margin-top:${-orb}px;border-color:${col}14;`;
          sysdiv.appendChild(ring);
        }
      });
    });

    // 太阳
    const sunR = 14 + (members.length / 4) * 3;
    const sun = document.createElement('div');
    sun.className = 'cv-sun';
    sun.textContent = label;
    sun.dataset.cat = cat;
    sun.style.cssText = `
      width:${sunR*2}px; height:${sunR*2}px;
      font-size:${Math.max(8, sunR*0.55)}px;
      background: radial-gradient(circle at 35% 35%, #fff 0%, ${col} 45%, rgba(0,0,0,.28) 100%);
      box-shadow: 0 0 ${sunR*1.5}px ${col}99;
      --cv-glow: ${col}88;
    `;
    sun.addEventListener('click', () => {
      const tabs = document.querySelectorAll('#cvCatTabs .cv-cat-tab');
      tabs.forEach(t => t.classList.toggle('active', t.dataset.cat === cat));
      cvState.cat = cat;
      cvBuildOrbit(cvGetFiltered());
    });
    sysdiv.appendChild(sun);

    // 行星
    layers.forEach((lm, li) => {
      const periodS = 24 + li * 12 + ci * 1.5;
      lm.forEach((g, mi) => {
        const orb = (54 + li * 40) + (mi % 2) * 10;
        const total = lm.length;
        const startDeg = ((360 / total) * mi + ci * 53 + li * 17) % 360;
        const delayS = -(Math.random() * periodS).toFixed(2);
        const pr = 8 + (g.hs / 100) * 10;
        const durS = (periodS + (Math.random()*4-2)).toFixed(1);

        const arm = document.createElement('div');
        arm.className = 'cv-arm';
        arm.style.cssText = `width:${orb}px;--cv-dur:${durS}s;--cv-delay:${delayS}s;--cv-start:${startDeg}deg;`;

        const planet = document.createElement('div');
        planet.className = 'cv-planet' + (cvState.selected===g.id?' selected':'');
        planet.textContent = g.abbr.length > 3 ? g.abbr.slice(0,3) : g.abbr;
        planet.dataset.id  = g.id;
        planet.dataset.cat = g.cat;
        planet.style.cssText = `
          width:${pr*2}px; height:${pr*2}px;
          font-size:${Math.max(6, pr*0.72)}px;
          background: radial-gradient(circle at 32% 32%, #fff 0%, ${col} 50%, rgba(0,0,0,.32) 100%);
          box-shadow: 0 0 ${pr*1.2}px ${col}77;
          --cv-glow: ${col}66;
          --cv-dur:${durS}s;
          --cv-delay:${delayS}s;
          --cv-start:${startDeg}deg;
        `;
        planet.addEventListener('click', e => { e.stopPropagation(); cvSelectGame(g.id); });
        planet.addEventListener('mouseenter', e => { cvHovered = g; cvShowCard(g, e.clientX, e.clientY); });
        planet.addEventListener('mouseleave', () => { cvHovered = null; });

        arm.appendChild(planet);
        sysdiv.appendChild(arm);
      });
    });

    container.appendChild(sysdiv);
  });
}

function cvGetFiltered() {
  let list = cvState.cat === 'all' ? ALL_GAMES : ALL_GAMES.filter(g => g.cat === cvState.cat);
  if (cvState.sort === 'score') list = [...list].sort((a,b) => b.score - a.score);
  else if (cvState.sort === 'new') list = [...list].sort((a,b) => a.hs - b.hs);
  else list = [...list].sort((a,b) => b.hs - a.hs);
  return list;
}

// ── 视图切换 ──────────────────────────────────────────────
window.cvSetView = function(v) {
  cvState.view = v;
  document.getElementById('cvBtnMap').classList.toggle('active', v==='map');
  document.getElementById('cvBtnList').classList.toggle('active', v==='list');
  const orbitEl  = document.getElementById('cvOrbitContainer');
  const listView = document.getElementById('cvListView');
  if (v === 'map') {
    if (orbitEl) orbitEl.style.display = 'block';
    listView.classList.remove('active');
  } else {
    if (orbitEl) orbitEl.style.display = 'none';
    listView.classList.add('active');
    cvRenderList();
  }
};

function cvRenderList() {
  const games = cvGetFiltered();
  const listEl = document.getElementById('cvListView');
  let html = '<div class="cv-list-grid">';
  games.forEach((g, i) => {
    const col = CAT_COLORS[g.cat] || '#888';
    const rank = i<3 ? ['🥇','🥈','🥉'][i] : '#'+(i+1);
    html += '<div class="cv-list-item'+(cvState.selected===g.id?' selected':'')+
      '" onclick="cvSelectGame(\''+g.id+'\')">'+
      '<div class="cv-list-rank'+(i<3?' cv-list-top3':'')+'">' + rank + '</div>'+
      '<div class="cv-list-abbr" style="background:'+col+'22;color:'+col+'">'+g.abbr+'</div>'+
      '<div class="cv-list-name">'+g.name+'</div>'+
      '<div class="cv-list-genre">'+g.cat+'</div>'+
      '<div class="cv-list-footer">'+
      '<span class="cv-list-score">'+g.score.toFixed(1)+'</span>'+
      (g.hot?'<span class="cv-list-hot">🔥</span>':'')+
      '</div></div>';
  });
  html += '</div>';
  listEl.innerHTML = html;
  const el = document.getElementById('cvStatusCount');
  if (el) el.textContent = '共 '+games.length+' 款游戏';
}

window.cvSelectGame = function(id) {
  const g = ALL_GAMES.find(x => x.id===id); if (!g) return;
  cvState.selected = id;
  cvShowCard(g, null, null);
  if (cvState.view==='list') cvRenderList();
  document.querySelectorAll('.cv-planet').forEach(el => {
    el.classList.toggle('selected', el.dataset.id === id);
  });
};

function cvRefreshPositions() {
  cvBuildOrbit(cvGetFiltered());
  const el = document.getElementById('cvStatusCount');
  if (el) el.textContent = '共 '+cvGetFiltered().length+' 款游戏';
}

// ── 初始化 ─────────────────────────────────────────────────
function cvInitCanvas() {
  cvDrawStars();
  window.addEventListener('resize', () => {
    cvDrawStars();
    cvBuildOrbit(cvGetFiltered());
  });
  cvBuildOrbit(cvGetFiltered());
  const el = document.getElementById('cvStatusCount');
  if (el) el.textContent = '共 '+cvGetFiltered().length+' 款游戏';
}"""

idx_s = html.index(OLD_JS_START)
idx_e = html.index(OLD_JS_END, idx_s)
html = html[:idx_s] + NEW_CANVAS_JS + html[idx_e:]
print('  replaced JS block')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

checks = ['cvBuildOrbit', 'cv-arm', 'cvOrbitSpin', 'cvStarCanvas', 'cvInitCanvas', 'cvRefreshPositions']
ok = all(c in html for c in checks)
print('OK: CSS orbit restored' if ok else 'ERROR')
for c in checks:
    print(f'  {"✓" if c in html else "✗"} {c}')
