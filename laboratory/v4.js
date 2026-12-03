/* V4 enhancement: reads the real V3 result; never changes the math or API. */
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const candidate = byId('candidate'), rounds = byId('rounds');
  const explorer = document.createElement('details');
  explorer.className = 'bound-explorer';
  explorer.innerHTML = '<summary>Xatolik chegarasi grafigi</summary><svg id="bound-plot" viewBox="0 0 340 168" role="img" aria-label="Raundlar soni va nazariy xatolik chegarasi"></svg><div class="bound-legend"><span>Miller–Rabin</span><span>Solovey–Strassen</span></div><p class="muted">Vertikal o‘q: log₁₀(P). Pastga tushgan sari murakkab sonni o‘tkazib yuborishning nazariy chegarasi kichrayadi. Bu tublik ehtimoli emas.</p>';
  document.querySelector('.bounds').after(explorer);
  const stale = document.createElement('p');
  stale.className = 'stale-result'; stale.id = 'stale-result'; stale.hidden = true;
  stale.setAttribute('role', 'status');
  stale.textContent = 'Kirish ma’lumotlari o‘zgardi. Quyidagi natija oldingi sinovga tegishli. Yangilash uchun qayta tekshiring.';
  byId('verdict').before(stale);
  const jump = document.createElement('button');
  jump.type = 'button'; jump.className = 'secondary trace-jump'; jump.hidden = true;
  jump.textContent = 'Matematik qadamlarni ko‘rish ↓';
  byId('algorithms').after(jump);
  jump.onclick = () => { const panel = byId('trace-panel'); panel.scrollIntoView({block:'start',behavior:'instant'}); byId('trace-algo').focus({preventScroll:true}); };
  const x = k => 43 + (k-1)*280/63;
  const y = log => 10 - log*3.5;
  const plot = () => {
    const k = Number(rounds.value), mr = -k*Math.log10(4), ss = -k*Math.log10(2);
    const grid = [0,-10,-20,-30,-40].map(v => `<line x1="43" x2="323" y1="${y(v)}" y2="${y(v)}" stroke="#d9dfd5"/><text x="37" y="${y(v)+4}" text-anchor="end" font-size="10" fill="#53655b">${v}</text>`).join('');
    byId('bound-plot').innerHTML = `${grid}<path d="M${x(1)} ${y(-Math.log10(4))} L${x(64)} ${y(-64*Math.log10(4))}" stroke="#185a43" stroke-width="2.5" fill="none"/><path d="M${x(1)} ${y(-Math.log10(2))} L${x(64)} ${y(-64*Math.log10(2))}" stroke="#526d91" stroke-width="2.5" fill="none"/><line x1="${x(k)}" x2="${x(k)}" y1="10" y2="150" stroke="#53655b" stroke-dasharray="3 3"/><circle cx="${x(k)}" cy="${y(mr)}" r="4" fill="#185a43"/><circle cx="${x(k)}" cy="${y(ss)}" r="4" fill="#526d91"/>${[1,16,32,48,64].map(v=>`<text x="${x(v)}" y="164" text-anchor="middle" font-size="10" fill="#53655b">${v}</text>`).join('')}`;
    byId('bound-plot').setAttribute('aria-label',`k = ${k}; Miller–Rabin log10 chegarasi ${mr.toFixed(2)}; Solovey–Strassen ${ss.toFixed(2)}`);
  };
  const refresh = () => {
    const normalized = candidate.value.replace(/[\s_]/g,'').replace(/^0+(?=\d)/,'');
    stale.hidden = !result || (result.n === normalized && result.k === Number(rounds.value));
    jump.hidden = !result || byId('trace-panel').hidden;
  };
  candidate.addEventListener('input', refresh); rounds.addEventListener('input', () => {plot(); refresh();});
  document.querySelectorAll('[data-number]').forEach(b => b.addEventListener('click', refresh));
  new MutationObserver(refresh).observe(byId('verdict'), {childList:true});
  plot(); refresh();
})();
