/* V4 enhancement: reads the real V3 result; never changes the math or API. */
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const candidate = byId('candidate'), rounds = byId('rounds');
  const stale = document.createElement('p');
  stale.className = 'stale-result'; stale.id = 'stale-result'; stale.hidden = true;
  stale.setAttribute('role', 'status');
  stale.textContent = 'Kirish ma’lumotlari o‘zgardi. Quyidagi natija oldingi sinovga tegishli. Yangilash uchun qayta tekshiring.';
  byId('verdict').before(stale);
  const refresh = () => {
    const normalized = candidate.value.replace(/[\s_]/g,'').replace(/^0+(?=\d)/,'');
    stale.hidden = !result || (result.n === normalized && result.k === Number(rounds.value));
  };
  candidate.addEventListener('input', refresh); rounds.addEventListener('input', refresh);
  document.querySelectorAll('[data-number]').forEach(b => b.addEventListener('click', refresh));
  new MutationObserver(refresh).observe(byId('verdict'), {childList:true});
  refresh();
})();
