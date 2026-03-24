#!/usr/bin/env python3
# 将方案2替换为截图风格：Canvas自由漂浮星云，无轨道环，3D球形节点，分类标签浮在集群中央

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ══════════════════════════════════════════════════════════════
# 1. 还原 HTML：将 cvOrbitContainer + cvStarCanvas 换回单 canvas
# ══════════════════════════════════════════════════════════════
if '<canvas id="cvStarCanvas"></canvas>' in html:
    html = html.replace(
        '    <canvas id="cvStarCanvas"></canvas>\n    <div id="cvOrbitContainer"></div>',
        '    <canvas id="cosmos-canvas"></canvas>',
        1
    )
    print('  restored canvas element')

# ══════════════════════════════════════════════════════════════
# 2. 移除之前注入的 CSS orbit 部分
# ══════════════════════════════════════════════════════════════
ORBIT_CSS_START = '\n    /* ── CSS 太阳系公转动画 ─────────────────────────────────────── */'
ORBIT_CSS_END   = '\n    /* ─────────────────────────────────────────────────────────── */\n'
if ORBIT_CSS_START in html and ORBIT_CSS_END in html:
    s = html.index(ORBIT_CSS_START)
    e = html.index(ORBIT_CSS_END) + len(ORBIT_CSS_END)
    html = html[:s] + html[e:]
    print('  removed orbit CSS')

# ══════════════════════════════════════════════════════════════
# 3. 替换 JS
# ══════════════════════════════════════════════════════════════
OLD_JS_START = '// ── CSS 太阳系动画（DOM版） ──────────────────────────────────────────────────'
OLD_JS_END_MARKER = '\n\n// ── 卡片 ─────────────────────────────────────────────────'

NEW_CANVAS_JS = r"""// ── 自由漂浮星云（Canvas 版） ────────────────────────────────────────────────

// 浮动参数分配
function assignFloat(positions) {
  positions.forEach(p => {
    p.floatAmpX  = 2.5 + Math.random() * 3.5;
    p.floatAmpY  = 2.5 + Math.random() * 4;
    p.floatFreqX = 0.28 + Math.random() * 0.28;
    p.floatFreqY = 0.22 + Math.random() * 0.38;
    p.floatPhX   = Math.random() * Math.PI * 2;
    p.floatPhY   = Math.random() * Math.PI * 2;
    p.baseX = p.x; p.baseY = p.y;
  });
}

function cvCalcPositions(games, W, H) {
  const groups = {};
  games.forEach(g => { if (!groups[g.cat]) groups[g.cat]=[]; groups[g.cat].push(g); });
  const catKeys = Object.keys(groups);
  const cx = W/2, cy = H/2;
  const clusterR = Math.min(W, H) * 0.40;
  const positions = [];

  catKeys.forEach((cat, ci) => {
    const angle = (ci / catKeys.length) * Math.PI * 2 - Math.PI/2;
    const ccx = cx + clusterR * Math.cos(angle);
    const ccy = cy + clusterR * Math.sin(angle);
    const members = groups[cat];
    members.forEach((g, mi) => {
      const a2 = (mi / members.length) * Math.PI * 2;
      const spread = 44 + members.length * 3.8;
      const nx = ccx + spread * Math.cos(a2) + (Math.random()-0.5)*16;
      const ny = ccy + spread * Math.sin(a2) + (Math.random()-0.5)*16;
      const r = 10 + (g.hs / 100) * 16;
      positions.push({game:g, x:nx, y:ny, r,
        baseX:nx, baseY:ny,
        floatAmpX:0, floatAmpY:0, floatFreqX:0, floatFreqY:0, floatPhX:0, floatPhY:0,
        clusterCX:ccx, clusterCY:ccy});
    });
  });
  assignFloat(positions);
  return positions;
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
  const canv = document.getElementById('cosmos-canvas');
  const listView = document.getElementById('cvListView');
  if (v === 'map') { canv.style.display='block'; listView.classList.remove('active'); }
  else { canv.style.display='none'; listView.classList.add('active'); cvRenderList(); }
};

// ── 列表渲染 ──────────────────────────────────────────────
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
};

// ── Canvas 初始化 ─────────────────────────────────────────
function cvInitCanvas() {
  cvCanvas = document.getElementById('cosmos-canvas');
  cvCtx = cvCanvas.getContext('2d');
  cvResizeCanvas();
  window.addEventListener('resize', cvResizeCanvas);
  cvCanvas.addEventListener('wheel', cvOnWheel, {passive:false});
  cvCanvas.addEventListener('mousedown', cvOnMouseDown);
  cvCanvas.addEventListener('mousemove', cvOnMouseMove);
  cvCanvas.addEventListener('mouseup', () => { cvDragging=false; cvCanvas.classList.remove('grabbing'); });
  cvCanvas.addEventListener('mouseleave', () => { cvDragging=false; });
  cvCanvas.addEventListener('click', cvOnClick);
  cvLoop();
}

function cvResizeCanvas() {
  if (!cvCanvas) return;
  const W = cvCanvas.offsetWidth, H = cvCanvas.offsetHeight;
  if (W===0||H===0) return;
  cvCanvas.width = W * devicePixelRatio;
  cvCanvas.height = H * devicePixelRatio;
  cvCtx.scale(devicePixelRatio, devicePixelRatio);
  cvRefreshPositions();
}

function cvRefreshPositions() {
  if (!cvCanvas) return;
  const W = cvCanvas.offsetWidth, H = cvCanvas.offsetHeight;
  if (W===0||H===0) return;
  cvNodePositions = cvCalcPositions(cvGetFiltered(), W, H);
  const el = document.getElementById('cvStatusCount');
  if (el) el.textContent = '共 '+cvGetFiltered().length+' 款游戏';
}

function cvLoop() {
  cvTime += 0.010;
  cvDrawCanvas();
  cvAnimFrame = requestAnimationFrame(cvLoop);
}

// ── 绘制（截图风格：自由漂浮星云） ────────────────────────
function cvDrawCanvas() {
  if (!cvCtx||!cvCanvas) return;
  const W = cvCanvas.offsetWidth, H = cvCanvas.offsetHeight;
  if (W===0||H===0) return;
  cvCtx.clearRect(0,0,W,H);

  // 背景
  cvCtx.fillStyle = '#040508';
  cvCtx.fillRect(0,0,W,H);

  // 背景星点（闪烁）
  for (let i=0; i<120; i++) {
    const sx = ((i*1337+7)*0.37)%W;
    const sy = ((i*983+13)*0.43)%H;
    const tw = 0.18 + 0.22*Math.abs(Math.sin(cvTime*0.25+i*0.8));
    cvCtx.globalAlpha = tw;
    cvCtx.beginPath(); cvCtx.arc(sx, sy, 0.6+0.5*(i%3)/3, 0, Math.PI*2);
    cvCtx.fillStyle='rgba(255,255,255,1)'; cvCtx.fill();
  }
  cvCtx.globalAlpha = 1;

  // ── 分类集群中心标签 ─────────────────────────────────────
  const catCenters = {};
  cvNodePositions.forEach(p => {
    if (!catCenters[p.game.cat]) catCenters[p.game.cat]={xs:[],ys:[]};
    catCenters[p.game.cat].xs.push(p.baseX);
    catCenters[p.game.cat].ys.push(p.baseY);
  });
  Object.entries(catCenters).forEach(([cat,c]) => {
    const cx2 = c.xs.reduce((a,b)=>a+b,0)/c.xs.length;
    const cy2 = c.ys.reduce((a,b)=>a+b,0)/c.ys.length;
    const col = CAT_COLORS[cat]||'#888';
    // 极淡背景光晕
    const pulse = 1 + 0.012*Math.sin(cvTime*0.35+cx2*0.003);
    const grad = cvCtx.createRadialGradient(cx2,cy2,0,cx2,cy2,90*pulse);
    grad.addColorStop(0, col+'0c'); grad.addColorStop(1,'transparent');
    cvCtx.beginPath(); cvCtx.arc(cx2,cy2,90*pulse,0,Math.PI*2);
    cvCtx.fillStyle=grad; cvCtx.fill();
    // 分类标签（截图风格：中灰，半透明）
    cvCtx.font = '500 13px -apple-system,"PingFang SC",sans-serif';
    cvCtx.textAlign='center'; cvCtx.textBaseline='middle';
    cvCtx.fillStyle = col+'55';
    cvCtx.fillText(CAT_LABELS[cat]||cat, cx2, cy2);
  });

  // ── 节点漂浮 + 绘制 ──────────────────────────────────────
  cvNodePositions.forEach(p => {
    // 实时漂浮坐标
    p.x = p.baseX + p.floatAmpX * Math.sin(cvTime * p.floatFreqX + p.floatPhX);
    p.y = p.baseY + p.floatAmpY * Math.sin(cvTime * p.floatFreqY + p.floatPhY);

    const g = p.game, col = CAT_COLORS[g.cat]||'#888';
    const isHover = cvHovered && cvHovered.id===g.id;
    const isSel   = cvState.selected===g.id;
    const r = p.r;
    const hotPulse = g.hot ? 1 + 0.035*Math.sin(cvTime*1.8+p.floatPhX) : 1;

    // 选中/悬停外环
    if (isSel||isHover) {
      cvCtx.beginPath(); cvCtx.arc(p.x, p.y, r*hotPulse+(isSel?10:6), 0, Math.PI*2);
      cvCtx.strokeStyle = col+(isSel?'50':'28');
      cvCtx.lineWidth = isSel?1.5:1; cvCtx.stroke();
    }

    // hot 光晕
    if (g.hot) {
      const aura = cvCtx.createRadialGradient(p.x,p.y,r*0.3,p.x,p.y,r*2.6*hotPulse);
      aura.addColorStop(0,col+'10'); aura.addColorStop(1,'transparent');
      cvCtx.beginPath(); cvCtx.arc(p.x,p.y,r*2.6*hotPulse,0,Math.PI*2);
      cvCtx.fillStyle=aura; cvCtx.fill();
    }

    // 节点球体（3D 径向渐变，匹配截图）
    const grad = cvCtx.createRadialGradient(
      p.x - r*0.28, p.y - r*0.32, r*0.05,
      p.x, p.y, r*hotPulse
    );
    grad.addColorStop(0, '#ffffff');           // 高光点
    grad.addColorStop(0.18, col+'ee');         // 颜色主体
    grad.addColorStop(0.65, col+'99');
    grad.addColorStop(1,   col+'20');          // 边缘渐隐
    cvCtx.beginPath(); cvCtx.arc(p.x, p.y, r*hotPulse, 0, Math.PI*2);
    cvCtx.fillStyle = grad; cvCtx.fill();

    // 节点内缩写文字
    const abbr = g.abbr.length>3 ? g.abbr.slice(0,3) : g.abbr;
    const fontSize = Math.max(7, Math.round(r*0.52));
    cvCtx.font = '600 '+fontSize+'px -apple-system,"PingFang SC",sans-serif';
    cvCtx.textAlign='center'; cvCtx.textBaseline='middle';
    cvCtx.fillStyle='rgba(255,255,255,0.92)';
    cvCtx.fillText(abbr, p.x, p.y);

    // 游戏名标签（节点下方，截图风格）
    const showLabel = isHover || isSel || r > 18;
    if (showLabel) {
      const name = g.name.length > 7 ? g.name.slice(0,7)+'…' : g.name;
      const lblSz = Math.max(9, Math.round(r*0.42));
      cvCtx.font = '400 '+lblSz+'px -apple-system,"PingFang SC",sans-serif';
      cvCtx.textAlign='center'; cvCtx.textBaseline='top';
      cvCtx.fillStyle = isSel
        ? 'rgba(230,232,238,.90)'
        : (isHover ? 'rgba(210,215,225,.80)' : 'rgba(180,185,200,.55)');
      cvCtx.fillText(name, p.x, p.y + r*hotPulse + 5);
    }
  });
}"""

idx_s = html.index(OLD_JS_START)
idx_e = html.index(OLD_JS_END_MARKER, idx_s)
html = html[:idx_s] + NEW_CANVAS_JS + html[idx_e:]

# ══════════════════════════════════════════════════════════════
# 4. 还原初始化调用
# ══════════════════════════════════════════════════════════════
html = html.replace('cvInitOrbit();', 'cvInitCanvas();', 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

checks = ['cvDrawCanvas', 'cosmos-canvas', 'cvInitCanvas', 'assignFloat', 'cvRefreshPositions']
ok = all(c in html for c in checks)
print('OK: nebula canvas patched' if ok else 'ERROR: some checks failed')
for c in checks:
    print(f'  {"✓" if c in html else "✗"} {c}')
