with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ── 替换 cvCalcPositions ────────────────────────────────────────────────────
old_calc = '''function cvCalcPositions(games, W, H) {
  const groups = {};
  games.forEach(g => { if (!groups[g.cat]) groups[g.cat]=[]; groups[g.cat].push(g); });
  const catKeys = Object.keys(groups);
  const cx = W/2, cy = H/2;
  const clusterR = Math.min(W, H) * 0.44;
  const positions = [];
  catKeys.forEach((cat, ci) => {
    const angle = (ci / catKeys.length) * Math.PI * 2 - Math.PI/2;
    const ccx = cx + clusterR * Math.cos(angle);
    const ccy = cy + clusterR * Math.sin(angle);
    const members = groups[cat];
    members.forEach((g, mi) => {
      const a = (mi / members.length) * Math.PI * 2;
      const spread = 48 + members.length * 3.5;
      const nx = ccx + spread * Math.cos(a);
      const ny = ccy + spread * Math.sin(a);
      const r = 10 + (g.hs / 100) * 16;
      positions.push({game:g, x:nx, y:ny, r, baseX:nx, baseY:ny,
        floatAmpX:0,floatAmpY:0,floatFreqX:0,floatFreqY:0,floatPhX:0,floatPhY:0});
    });
  });
  assignFloat(positions);
  return positions;
}'''

new_calc = '''// ── 太阳系公转布局 ────────────────────────────────────────────────────────
// cvClusterCenters: [{cat, cx, cy, col}]
let cvClusterCenters = [];

function cvCalcPositions(games, W, H) {
  const groups = {};
  games.forEach(g => { if (!groups[g.cat]) groups[g.cat]=[]; groups[g.cat].push(g); });
  const catKeys = Object.keys(groups);
  const cx = W/2, cy = H/2;
  const clusterR = Math.min(W, H) * 0.44;
  const positions = [];
  cvClusterCenters = [];

  catKeys.forEach((cat, ci) => {
    const sunAngle = (ci / catKeys.length) * Math.PI * 2 - Math.PI/2;
    const ccx = cx + clusterR * Math.cos(sunAngle);
    const ccy = cy + clusterR * Math.sin(sunAngle);
    cvClusterCenters.push({ cat, cx: ccx, cy: ccy, col: CAT_COLORS[cat]||'#888' });

    const members = groups[cat];
    // 将成员按热度分层：最多3层轨道
    const layers = [];
    members.forEach((g, mi) => {
      const layer = Math.floor(mi / 4); // 每层最多4个
      if (!layers[layer]) layers[layer] = [];
      layers[layer].push(g);
    });

    layers.forEach((layerMembers, li) => {
      // 轨道半径：随层数递增；越外越慢
      const baseOrbitR = 52 + li * 38;
      // 公转速度：越外越慢（开普勒定律感）
      const baseSpeed = 0.008 / (1 + li * 0.35);

      layerMembers.forEach((g, mi) => {
        const initAngle = (mi / layerMembers.length) * Math.PI * 2
                         + ci * 0.7;                  // 各类星系初相偏移，避免重叠
        const r = 9 + (g.hs / 100) * 14;
        // 轻微随机扰动（保持轨道感但各节点不完全重叠）
        const rOrb = baseOrbitR + (mi % 3) * 8;
        const spd  = baseSpeed * (0.85 + Math.random() * 0.30);
        const breathAmp  = 0.018 + Math.random() * 0.022;
        const breathFreq = 0.25 + Math.random() * 0.30;
        const wobbleAmp  = 0.010 + Math.random() * 0.010;
        const wobbleFreq = 0.18 + Math.random() * 0.20;
        positions.push({
          game: g,
          x: ccx, y: ccy,          // 初始位置（会在 draw 中实时计算）
          r,
          // 公转参数
          orbitCX: ccx, orbitCY: ccy,
          orbitR: rOrb,
          orbitAngle0: initAngle,
          orbitSpeed: spd,
          breathAmp, breathFreq,
          wobbleAmp, wobbleFreq,
          layer: li,
        });
      });
    });
  });
  return positions;
}'''

# ── 替换 cvDrawCanvas 中的节点位置更新 ──────────────────────────────────────
old_cluster_halo = '''  // 分类聚类光晕 + 水印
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
    const pulse = 1 + 0.015*Math.sin(cvTime*0.4);
    const grad = cvCtx.createRadialGradient(cx2,cy2,0,cx2,cy2,105*pulse);
    grad.addColorStop(0, col+'10'); grad.addColorStop(1,'transparent');
    cvCtx.beginPath(); cvCtx.arc(cx2,cy2,105*pulse,0,Math.PI*2);
    cvCtx.fillStyle=grad; cvCtx.fill();
    // 水印标签
    cvCtx.font = '11px -apple-system,"PingFang SC",sans-serif';
    cvCtx.textAlign='center'; cvCtx.textBaseline='middle';
    cvCtx.fillStyle = col+'22';
    cvCtx.fillText(CAT_LABELS[cat]||cat, cx2, cy2);
  });

  // 同类极淡连线
  cvNodePositions.forEach((pa,i) => {
    cvNodePositions.forEach((pb,j) => {
      if (j<=i||pa.game.cat!==pb.game.cat) return;
      const dist = Math.hypot(pa.baseX-pb.baseX,pa.baseY-pb.baseY);
      if (dist>105) return;
      cvCtx.beginPath(); cvCtx.moveTo(pa.x,pa.y); cvCtx.lineTo(pb.x,pb.y);
      cvCtx.strokeStyle='rgba(255,255,255,'+(( 1-dist/105)*0.04)+')';
      cvCtx.lineWidth=0.8; cvCtx.stroke();
    });
  });

  // 节点（漂浮动画）
  cvNodePositions.forEach(p => {
    // 实时漂浮坐标（基准+正弦偏移）
    p.x = p.baseX + p.floatAmpX * Math.sin(cvTime * p.floatFreqX + p.floatPhX);
    p.y = p.baseY + p.floatAmpY * Math.sin(cvTime * p.floatFreqY + p.floatPhY);'''

new_cluster_halo = '''  // ── 1. 恒星中心光晕 + 水印 ───────────────────────────────────────────────
  cvClusterCenters.forEach(sun => {
    const pulse = 1 + 0.018 * Math.sin(cvTime * 0.35 + sun.cx * 0.003);
    const sunR  = 14 * pulse;
    // 大光晕
    const aura = cvCtx.createRadialGradient(sun.cx, sun.cy, 0, sun.cx, sun.cy, 80 * pulse);
    aura.addColorStop(0, sun.col + '18');
    aura.addColorStop(0.5, sun.col + '08');
    aura.addColorStop(1, 'transparent');
    cvCtx.beginPath(); cvCtx.arc(sun.cx, sun.cy, 80 * pulse, 0, Math.PI * 2);
    cvCtx.fillStyle = aura; cvCtx.fill();
    // 恒星核心
    const coreG = cvCtx.createRadialGradient(sun.cx - sunR*0.2, sun.cy - sunR*0.3, 0, sun.cx, sun.cy, sunR);
    coreG.addColorStop(0, sun.col + 'dd');
    coreG.addColorStop(0.6, sun.col + '88');
    coreG.addColorStop(1, sun.col + '22');
    cvCtx.beginPath(); cvCtx.arc(sun.cx, sun.cy, sunR, 0, Math.PI * 2);
    cvCtx.fillStyle = coreG; cvCtx.fill();
    cvCtx.beginPath(); cvCtx.arc(sun.cx, sun.cy, sunR, 0, Math.PI * 2);
    cvCtx.strokeStyle = sun.col + '55'; cvCtx.lineWidth = 1; cvCtx.stroke();
    // 水印文字
    cvCtx.font = '11px -apple-system,"PingFang SC",sans-serif';
    cvCtx.textAlign = 'center'; cvCtx.textBaseline = 'top';
    cvCtx.fillStyle = sun.col + '44';
    cvCtx.fillText(CAT_LABELS[sun.cat] || sun.cat, sun.cx, sun.cy + sunR + 4);
  });

  // ── 2. 轨道环（各层）──────────────────────────────────────────────────────
  // 按 (cat, layer) 分组，绘制对应半径的轨道圆
  const orbitRings = {};
  cvNodePositions.forEach(p => {
    const key = p.game.cat + '_' + p.layer;
    if (!orbitRings[key]) {
      orbitRings[key] = { cx: p.orbitCX, cy: p.orbitCY, r: p.orbitR, col: CAT_COLORS[p.game.cat]||'#888' };
    }
  });
  Object.values(orbitRings).forEach(ring => {
    cvCtx.beginPath();
    cvCtx.arc(ring.cx, ring.cy, ring.r, 0, Math.PI * 2);
    cvCtx.strokeStyle = ring.col + '12';
    cvCtx.lineWidth = 0.6;
    cvCtx.setLineDash([3, 8]);
    cvCtx.stroke();
    cvCtx.setLineDash([]);
  });

  // ── 3. 节点公转位置计算 ───────────────────────────────────────────────────
  cvNodePositions.forEach(p => {
    // 当前公转角 = 初始角 + 速度×时间
    const angle = p.orbitAngle0 + p.orbitSpeed * cvTime;
    // 半径呼吸感（轻微）
    const rNow = p.orbitR * (1 + p.breathAmp * Math.sin(p.breathFreq * cvTime + p.orbitAngle0));
    // 速度微扰（sin波）
    const wobble = p.wobbleAmp * Math.sin(p.wobbleFreq * cvTime + p.orbitAngle0 * 1.3);
    p.x = p.orbitCX + rNow * Math.cos(angle + wobble);
    p.y = p.orbitCY + rNow * Math.sin(angle + wobble);'''

html = html.replace(old_calc, new_calc)
html = html.replace(old_cluster_halo, new_cluster_halo)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

# 验证替换
if 'orbitCX' in html and 'cvClusterCenters' in html:
    print('OK: orbital animation patched')
else:
    print('ERROR: replacement not found')
