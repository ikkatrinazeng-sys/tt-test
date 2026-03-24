// ============================================================
// SHARED JS — Inject left sidebar & right sidebar
// ============================================================

// Left sidebar HTML
const leftSidebarHTML = `
<div class="nav-section">
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M11.293 2.293a1 1 0 0 1 1.414 0l8 8A1 1 0 0 1 20 12h-1v7a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1v-4h-2v4a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-7H4a1 1 0 0 1-.707-1.707l8-8z"/></svg></span>
    <a href="index.html" style="color:inherit;text-decoration:none;">首页</a>
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M3 3a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V3zm6 6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1V9zm6-3a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v15a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1V6z"/></svg></span>
    排行榜
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M10.788 3.21c.448-1.077 1.976-1.077 2.424 0l2.082 5.006 5.404.434c1.164.093 1.636 1.545.749 2.305l-4.117 3.527 1.257 5.273c.271 1.136-.964 2.033-1.96 1.425L12 18.354l-4.502 2.825c-.996.608-2.231-.29-1.96-1.425l1.257-5.273-4.117-3.527c-.887-.76-.415-2.212.749-2.305l5.404-.434 2.082-5.005z" clip-rule="evenodd"/></svg></span>
    发现
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M4.5 9.75a6 6 0 0 1 11.573-2.226 3.75 3.75 0 0 1 4.133 4.303A4.5 4.5 0 0 1 18 20.25H6.75a5.25 5.25 0 0 1-4.117-8.527A5.977 5.977 0 0 1 4.5 9.75z" clip-rule="evenodd"/></svg></span>
    云游戏
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M2.25 5.25a3 3 0 0 1 3-3h13.5a3 3 0 0 1 3 3V15a3 3 0 0 1-3 3h-3v.257c0 .597.237 1.17.659 1.591l.621.622a.75.75 0 0 1-.53 1.28h-9a.75.75 0 0 1-.53-1.28l.621-.622a2.25 2.25 0 0 0 .659-1.59V18h-3a3 3 0 0 1-3-3V5.25zm1.5 0v7.5a1.5 1.5 0 0 0 1.5 1.5h13.5a1.5 1.5 0 0 0 1.5-1.5v-7.5a1.5 1.5 0 0 0-1.5-1.5H5.25a1.5 1.5 0 0 0-1.5 1.5z" clip-rule="evenodd"/></svg></span>
    PC 游戏
  </div>
</div>
<div class="nav-divider"></div>
<div class="nav-section">
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M3 6a3 3 0 0 1 3-3h2.25a3 3 0 0 1 3 3v2.25a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V6zm9.75 0a3 3 0 0 1 3-3H18a3 3 0 0 1 3 3v2.25a3 3 0 0 1-3 3h-2.25a3 3 0 0 1-3-3V6zM3 15.75a3 3 0 0 1 3-3h2.25a3 3 0 0 1 3 3V18a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-2.25zm9.75 0a3 3 0 0 1 3-3H18a3 3 0 0 1 3 3V18a3 3 0 0 1-3 3h-2.25a3 3 0 0 1-3-3v-2.25z" clip-rule="evenodd"/></svg></span>
    动态
  </div>
  <div class="nav-item">
    <span class="nav-icon" style="color:#2dccba;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M12 2.25c-5.385 0-9.75 4.365-9.75 9.75s4.365 9.75 9.75 9.75 9.75-4.365 9.75-9.75S17.385 2.25 12 2.25zM12.75 9a.75.75 0 0 0-1.5 0v2.25H9a.75.75 0 0 0 0 1.5h2.25V15a.75.75 0 0 0 1.5 0v-2.25H15a.75.75 0 0 0 0-1.5h-2.25V9z" clip-rule="evenodd"/></svg></span>
    发布
  </div>
</div>
<div class="nav-divider"></div>
<div class="nav-section">
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M4.804 21.644A6.707 6.707 0 0 0 6 21.75a6.721 6.721 0 0 0 3.583-1.029c.774.182 1.584.279 2.417.279 5.322 0 9.75-3.97 9.75-9 0-5.03-4.428-9-9.75-9s-9.75 3.97-9.75 9c0 2.409 1.025 4.587 2.674 6.192.232.226.277.428.254.543a3.73 3.73 0 0 1-.814 1.686.75.75 0 0 0 .44 1.223z" clip-rule="evenodd"/></svg></span>
    论坛
  </div>
  <div class="nav-item">
    <span class="nav-game-thumb" style="background:linear-gradient(135deg,#7c4dff,#e040fb);font-size:13px;">😈</span>
    地府有点忙
  </div>
  <div class="nav-item">
    <span class="nav-game-thumb" style="background:linear-gradient(135deg,#42a5f5,#1565c0);font-size:13px;">🚀</span>
    明日方舟：终末地
  </div>
  <div class="nav-item">
    <span class="nav-game-thumb" style="background:linear-gradient(135deg,#ff8a65,#d84315);font-size:13px;">🔮</span>
    重返未来：1999
  </div>
  <div class="nav-item">
    <span class="nav-game-thumb" style="background:linear-gradient(135deg,#fda4af,#fb7185);font-size:13px;">🏘️</span>
    心动小镇
  </div>
</div>
<div class="nav-divider"></div>
<div class="nav-section">
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M12 6.75a5.25 5.25 0 0 1 6.775-5.025.75.75 0 0 1 .313 1.248l-3.32 3.319c.063.475.276.934.641 1.299.365.365.824.578 1.3.641l3.318-3.319a.75.75 0 0 1 1.248.313 5.25 5.25 0 0 1-5.472 6.756c-1.018-.086-1.87.1-2.309.634L7.344 21.3A3.298 3.298 0 1 1 2.7 16.657l8.684-7.151c.533-.44.72-1.291.634-2.309A5.342 5.342 0 0 1 12 6.75z" clip-rule="evenodd"/></svg></span>
    TapTap 制造
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M8.25 10.875a2.625 2.625 0 1 1 5.25 0 2.625 2.625 0 0 1-5.25 0z"/><path fill-rule="evenodd" d="M12 2.25c-5.385 0-9.75 4.365-9.75 9.75s4.365 9.75 9.75 9.75 9.75-4.365 9.75-9.75S17.385 2.25 12 2.25zm-1.125 4.5a4.125 4.125 0 1 0 2.338 7.524l2.007 2.006a.75.75 0 1 0 1.06-1.06l-2.006-2.007a4.125 4.125 0 0 0-3.399-6.463z" clip-rule="evenodd"/></svg></span>
    聚光灯 GameJam
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path fill-rule="evenodd" d="M14.447 3.026a.75.75 0 0 1 .527.921l-4.5 16.5a.75.75 0 0 1-1.448-.394l4.5-16.5a.75.75 0 0 1 .921-.527zM16.72 6.22a.75.75 0 0 1 1.06 0l5.25 5.25a.75.75 0 0 1 0 1.06l-5.25 5.25a.75.75 0 1 1-1.06-1.06L21.44 12l-4.72-4.72a.75.75 0 0 1 0-1.06zm-9.44 0a.75.75 0 0 1 0 1.06L2.56 12l4.72 4.72a.75.75 0 0 1-1.06 1.06L.97 12.53a.75.75 0 0 1 0-1.06l5.25-5.25a.75.75 0 0 1 1.06 0z" clip-rule="evenodd"/></svg></span>
    开发者中心
  </div>
  <div class="nav-item">
    <span class="nav-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M18.375 2.25c-1.035 0-1.875.84-1.875 1.875v15.75c0 1.035.84 1.875 1.875 1.875h.75c1.035 0 1.875-.84 1.875-1.875V4.125c0-1.036-.84-1.875-1.875-1.875h-.75zM9.75 8.625c0-1.036.84-1.875 1.875-1.875h.75c1.036 0 1.875.84 1.875 1.875v11.25c0 1.035-.84 1.875-1.875 1.875h-.75a1.875 1.875 0 0 1-1.875-1.875V8.625zM3 13.125c0-1.036.84-1.875 1.875-1.875h.75c1.036 0 1.875.84 1.875 1.875v6.75c0 1.035-.84 1.875-1.875 1.875h-.75A1.875 1.875 0 0 1 3 19.875v-6.75z"/></svg></span>
    创作者中心
  </div>
</div>`;

// Right sidebar HTML (publisher + related games)
const rightSidebarHTML = `
<!-- Publisher -->
<div class="publisher-card">
  <div class="publisher-avatar">✨</div>
  <div class="publisher-info">
    <div class="publisher-name">腾讯</div>
    <div class="publisher-meta">5.4 万评价 · 107 万关注</div>
  </div>
  <button class="btn-follow">关注</button>
</div>
<div class="publisher-games">
  <div class="pub-game-thumb ic-seer">🐾</div>
  <div class="pub-game-thumb ic-kog">⚔️</div>
  <div class="pub-game-thumb ic-naruto">🍥</div>
  <div class="pub-game-thumb ic-nikke">💎</div>
  <div class="pub-game-thumb" style="background:linear-gradient(135deg,#a855f7,#6d28d9);">🔮</div>
  <div class="pub-game-thumb" style="background:linear-gradient(135deg,#f472b6,#ec4899);">🎀</div>
</div>

<!-- Related Games -->
<div class="rs-title">相关游戏</div>
<div class="rg-item">
  <div class="rg-icon ic-seer">🐾</div>
  <div class="rg-info">
    <div class="rg-name">赛尔号</div>
    <div class="rg-meta"><span class="rg-rating">★ 5.9</span><span class="rg-sub">02月11日 春节版本更新</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-naruto">🍥</div>
  <div class="rg-info">
    <div class="rg-name">火影忍者：忍者新世代</div>
    <div class="rg-meta"><span class="rg-rating">★ 6.1</span><span class="rg-sub">卡牌 · 回合制 · 火影</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-kog">⚔️</div>
  <div class="rg-info">
    <div class="rg-name">王者荣耀世界</div>
    <div class="rg-meta"><span class="rg-expect-badge">期待值 7.8</span><span class="rg-sub">4月10日 PC 端上线</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-nikke">💎</div>
  <div class="rg-info">
    <div class="rg-name">胜利女神：新的希望</div>
    <div class="rg-meta"><span class="rg-rating">★ 7.3</span><span class="rg-sub">二次元 · 卡牌 · 末日</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-yin">☯️</div>
  <div class="rg-info">
    <div class="rg-name">阴阳师</div>
    <div class="rg-meta"><span class="rg-rating">★ 7.3</span><span class="rg-sub">卡牌 · 养成 · 回合制</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-dnf">🗡️</div>
  <div class="rg-info">
    <div class="rg-name">地下城与勇士：起源</div>
    <div class="rg-meta"><span class="rg-rating">★ 3.8</span><span class="rg-sub">5天前 新版本更新</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-xipu">🐱</div>
  <div class="rg-info">
    <div class="rg-name">西普大陆</div>
    <div class="rg-meta"><span class="rg-rating">★ 6.7</span><span class="rg-sub">抓宠 · 养成 · 怀旧</span></div>
  </div>
</div>
<div class="rg-item">
  <div class="rg-icon ic-data">🌐</div>
  <div class="rg-info">
    <div class="rg-name">超数据世界</div>
    <div class="rg-meta"><span class="rg-rating">★ 9.1</span><span class="rg-tap-badge">Tap推荐</span><span class="rg-sub">角色扮演 · 冒险 · 独立游戏</span></div>
  </div>
</div>`;

// ============================================================
// AI FLOAT BUTTON HTML
// ============================================================
const aiFloatHTML = `
<button class="ai-float-btn" id="aiFloatBtn" title="TapTap AI">
  <img src="ai-logo.png" alt="AI" />
</button>

<div class="ai-chat-panel" id="aiChatPanel">
  <div class="acp-topbar">
    <div class="acp-topbar-icon" title="历史记录">
      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><polyline points="12 6 12 12 15 15"/></svg>
    </div>
    <div class="acp-topbar-icon" title="新对话" id="acpNewChat">
      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M3 9h18M9 21V9"/></svg>
    </div>
    <div class="acp-topbar-icon" title="收起" id="acpClose">
      <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>
    </div>
  </div>
  <div class="acp-headline" id="acpHeadline">今天我能帮你什么？</div>
  <div class="acp-messages" id="acpMessages"></div>
  <div class="acp-input-wrap">
    <textarea id="acpInput" placeholder="随便问点什么…" rows="1"></textarea>
    <div class="acp-input-row">
      <button class="acp-attach-btn" title="附件">📎</button>
      <button class="acp-send-btn" id="acpSendBtn">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M3.478 2.405a.75.75 0 0 0-.926.94l2.432 7.905H13.5a.75.75 0 0 1 0 1.5H4.984l-2.432 7.905a.75.75 0 0 0 .926.94 60.519 60.519 0 0 0 18.445-8.986.75.75 0 0 0 0-1.218A60.517 60.517 0 0 0 3.478 2.405z"/></svg>
      </button>
    </div>
  </div>
  <div class="acp-chips" id="acpChips">
    <div class="acp-chip" data-q="三角洲行动怎么玩？">🎮 三角洲行动怎么玩？</div>
    <div class="acp-chip" data-q="推荐热门游戏">🔥 推荐热门游戏</div>
    <div class="acp-chip" data-q="最新上线的游戏有哪些？">🆕 最新上线游戏</div>
  </div>
</div>`;

// ============================================================
// Inject
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
  const ls = document.getElementById('leftSidebar');
  if (ls) ls.innerHTML = leftSidebarHTML;
  const rs = document.getElementById('rightSidebar');
  if (rs) rs.innerHTML = rightSidebarHTML;

  // Inject AI float button + panel into body
  const aiWrapper = document.createElement('div');
  aiWrapper.innerHTML = aiFloatHTML;
  while (aiWrapper.firstChild) document.body.appendChild(aiWrapper.firstChild);

  // ── AI Float Chat Logic ──
  const floatBtn = document.getElementById('aiFloatBtn');
  const panel    = document.getElementById('aiChatPanel');
  const closeBtn = document.getElementById('acpClose');
  const newBtn   = document.getElementById('acpNewChat');
  const input    = document.getElementById('acpInput');
  const sendBtn  = document.getElementById('acpSendBtn');
  const messages = document.getElementById('acpMessages');
  const headline = document.getElementById('acpHeadline');
  const chips    = document.getElementById('acpChips');

  if (!floatBtn) return;

  const AI_REPLIES = {
    '三角洲行动': '三角洲行动是一款硬核军事射击游戏，支持大规模多人战场对抗。建议从训练场开始熟悉操作，初始推荐选择突击手兵种，然后逐步解锁其他兵种配置 🎯',
    '热门游戏': '当前热门游戏推荐：\n① 三角洲行动 ⭐8.5 — 军事射击\n② Phigros — 音乐节奏 ⭐9.6\n③ 泰拉瑞亚 — 沙盒冒险 ⭐8.9\n④ 心动小镇 — 模拟经营 ⭐8.8',
    '最新': '近期上线/预下载游戏：\n🆕 三角洲行动（3月26日正式上线）\n🆕 梦境护卫队（5天前首发）\n🔥 Phigros 测试版持续更新中',
    'default': '你好！我是 TapTap AI，可以帮你找游戏、查攻略、了解最新动态。有什么想问的？😊'
  };

  function getReply(q) {
    if (q.includes('三角洲') || q.includes('delta')) return AI_REPLIES['三角洲行动'];
    if (q.includes('热门') || q.includes('推荐')) return AI_REPLIES['热门游戏'];
    if (q.includes('最新') || q.includes('上线')) return AI_REPLIES['最新'];
    return AI_REPLIES['default'];
  }

  function addMsg(text, role) {
    const div = document.createElement('div');
    div.className = 'acp-msg ' + role;
    div.textContent = text;
    messages.appendChild(div);
    messages.scrollTop = messages.scrollHeight;
    return div;
  }

  async function sendMessage(q) {
    q = q.trim();
    if (!q) return;
    headline.style.display = 'none';
    chips.style.display = 'none';
    input.value = '';
    autoResize();
    addMsg(q, 'user');
    const typingDiv = document.createElement('div');
    typingDiv.className = 'acp-msg ai';
    typingDiv.innerHTML = '<div class="acp-typing"><span></span><span></span><span></span></div>';
    messages.appendChild(typingDiv);
    messages.scrollTop = messages.scrollHeight;
    await new Promise(r => setTimeout(r, 900 + Math.random() * 600));
    typingDiv.remove();
    const reply = getReply(q);
    const replyDiv = addMsg('', 'ai');
    for (let i = 0; i < reply.length; i++) {
      replyDiv.textContent += reply[i];
      messages.scrollTop = messages.scrollHeight;
      await new Promise(r => setTimeout(r, 18));
    }
  }

  floatBtn.addEventListener('click', () => panel.classList.toggle('open'));
  closeBtn.addEventListener('click', () => panel.classList.remove('open'));
  sendBtn.addEventListener('click', () => sendMessage(input.value));
  input.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(input.value); }
  });
  chips.querySelectorAll('.acp-chip').forEach(chip => {
    chip.addEventListener('click', () => sendMessage(chip.dataset.q));
  });
  newBtn.addEventListener('click', () => {
    messages.innerHTML = '';
    headline.style.display = '';
    chips.style.display = '';
    input.value = '';
  });

  function autoResize() {
    input.style.height = 'auto';
    input.style.height = Math.min(input.scrollHeight, 80) + 'px';
  }
  input.addEventListener('input', autoResize);
});
