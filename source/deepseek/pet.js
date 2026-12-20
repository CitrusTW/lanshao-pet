(() => {
  if (document.getElementById('lanshao-companion')) return;
  const host = document.createElement('div');
  host.id = 'lanshao-companion';
  host.style.cssText = 'all:initial;position:fixed;bottom:22vh;right:16px;z-index:2147483646';
  const root = host.attachShadow({mode:'open'});
  const style = document.createElement('style');
  style.textContent = `
    button {display:block;width:108px;height:117px;cursor:grab;border:0;padding:0;
      touch-action:none;background:transparent url("${chrome.runtime.getURL('spritesheet.png')}") no-repeat;
      background-size:800% 900%;filter:drop-shadow(0 3px 3px #17263b24)}
    button:active {cursor:grabbing}
    button:focus-visible {outline:2px solid #4987dd;border-radius:16px}
    @media(max-width:600px){button{width:72px;height:78px}}
  `;
  const pet = document.createElement('button');
  pet.title = '岚少 · 点击挥手，拖动跑步，右键写轮眼，按数字 1–9 预览';
  pet.setAttribute('aria-label', pet.title);
  root.append(style, pet);
  document.body.append(host);

  const names = ['idle','running-right','running-left','waving','jumping','failed','waiting','running','review'];
  const frames = [6,8,8,4,5,8,6,6,6];
  const delays = [360,105,105,210,120,155,200,160,220];
  let row = -1, frame = 0, tick, action = 3, until = Date.now()+1600;
  let pending = 0, streaming = 0, drag, moved = false;
  function animate() {
    pet.style.backgroundPosition = (frame / 7 * 100) + '% ' + (row / 8 * 100) + '%';
    frame = (frame+1) % frames[row];
    tick = setTimeout(animate, delays[row]);
  }
  function refresh() {
    const now = Date.now();
    const next = drag && moved ? drag.row : now < until ? action :
      now < streaming ? 7 : now < pending ? 6 : 0;
    if (next === row) return;
    clearTimeout(tick);
    row = next;
    frame = 0;
    pet.dataset.state = names[row];
    animate();
  }
  function play(n) {
    action = n;
    until = Date.now() + Math.max(1800,frames[n]*delays[n]*2);
    refresh();
  }
  function place(x,y) {
    host.style.left = Math.max(0,Math.min(innerWidth-pet.offsetWidth,x))+'px';
    host.style.top = Math.max(0,Math.min(innerHeight-pet.offsetHeight,y))+'px';
    host.style.right = host.style.bottom = 'auto';
  }
  pet.onpointerdown = e => {
    if (e.button !== 0) return;
    moved = false;
    drag = {x:e.clientX,y:e.clientY,left:host.offsetLeft,top:host.offsetTop,last:e.clientX,row:1};
    pet.setPointerCapture(e.pointerId);
  };
  pet.onpointermove = e => {
    if (!drag) return;
    const dx = e.clientX-drag.x, dy = e.clientY-drag.y;
    if (!moved && Math.hypot(dx,dy)<5) return;
    moved = true;
    if (drag.last !== e.clientX) drag.row = e.clientX > drag.last ? 1 : 2;
    drag.last = e.clientX;
    place(drag.left+dx,drag.top+dy);
    refresh();
  };
  pet.onlostpointercapture = () => { drag = null; refresh(); };
  pet.onclick = e => { if (!moved || !e.detail) play(3); };
  pet.oncontextmenu = e => { e.preventDefault(); play(4); };
  pet.onkeydown = e => {
    if (/^[1-9]$/.test(e.key)) { e.stopPropagation(); play(Number(e.key)-1); }
  };
  window.addEventListener('resize', () => {
    if (host.style.left) place(host.offsetLeft,host.offsetTop);
  });

  // Observe control labels and output changes without reading conversation text.
  const stop = '[aria-label*="停止生成"],[title*="停止生成"],[aria-label="停止"],[aria-label*="Stop generating" i],[aria-label="Stop" i],[title="Stop" i]';
  function sent() {
    until = streaming = 0;
    pending = Date.now()+15000;
    refresh();
  }
  document.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.isComposing && !e.shiftKey && !e.ctrlKey && !e.altKey &&
        (e.target.matches('textarea') || e.target.isContentEditable)) sent();
  }, true);
  document.addEventListener('click', e => {
    if (e.target.closest('[aria-label="发送"],[title="发送"],[aria-label="Send" i],button[type=submit]')) sent();
  }, true);
  function working() {
    pending = 0;
    streaming = Date.now()+2600;
    refresh();
  }
  new MutationObserver(records => {
    for (const record of records) {
      const el = record.target.nodeType === 1 ? record.target : record.target.parentElement;
      if (el?.closest('.ds-markdown,[data-message-author-role="assistant"],[aria-busy="true"][role="log"]')) {
        working();
        break;
      }
    }
  }).observe(document.body,{subtree:true,childList:true,characterData:true});
  setInterval(() => {
    if (document.querySelector(stop)?.getClientRects().length) working();
    else refresh();
  },300);
  refresh();
})();
