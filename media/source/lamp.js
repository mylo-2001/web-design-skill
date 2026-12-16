// One drawn lamp, posed with CSS variables: --a lower arm, --b upper arm, --c head, --on light.
let lampId = 0;
window.lamp = (body = '#ff6244', metal = '#0e2322', light = '#ffe7a3', reach = 430) => {
  const id = 'beam' + lampId++;
  return `<svg class="lamp" viewBox="-260 -400 520 420" aria-hidden="true"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${light}" stop-opacity=".85"/><stop offset="1" stop-color="${light}" stop-opacity="0"/></linearGradient></defs>
  <g class="a1"><path d="M0 0V-180" stroke="${metal}" stroke-width="11" stroke-linecap="round"/>
  <g class="a2"><path d="M0 0V-165" stroke="${metal}" stroke-width="11" stroke-linecap="round"/><circle r="13" fill="${body}"/>
  <g class="a3"><path class="beam" fill="url(#${id})" d="M-50 52L-${reach * .42} ${reach}H${reach * .42}L50 52z"/><circle class="bulb" cy="50" r="19" fill="#fff6d8"/><path d="M-17-22Q0-34 17-22L54 46Q56 54 48 54H-48Q-56 54-54 46z" fill="${body}"/><circle r="8" fill="${metal}"/></g></g></g>
  <rect x="-78" y="-10" width="156" height="22" rx="11" fill="${body}"/></svg>`;
};
document.querySelectorAll('[data-lamp]').forEach((el) => { el.innerHTML = lamp(...el.dataset.lamp.split(',').map((v, i) => i === 3 ? +v : v)); });
