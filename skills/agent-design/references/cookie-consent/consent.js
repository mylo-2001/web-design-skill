/* Cookie consent without a library. MIT, mylo-2001.
   Nothing optional runs before a yes. Set window.CONSENT before this file; see guide.md.
   Scripts that wait:  <script type="text/plain" data-consent="analytics" data-src="https://…"></script>
   Frames that wait:   <div data-consent-frame="maps" data-src="https://…" data-title="Map"></div>
   Looks: bar, inline, welcome, card, split, centre, capsule, glass, band, grid, side, steps, block, bold, sheet, mini, choice. Settings: list or tabs
             ask: 'place' shows no banner at all; each map or video asks where it stands
   Reopen:             <button type="button" data-consent-open>Cookie settings</button> */
(() => {
  const el = (tag, props = {}, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(props)) k in n && k !== 'list' ? n[k] = v : n.setAttribute(k, v); n.append(...kids.filter(Boolean)); return n; };
  const T = {
    en: { title: 'Your choice about cookies', text: 'Necessary cookies keep the site working. The others run only if you say yes.', all: 'Accept all', none: 'Only necessary', choose: 'Choose', save: 'Save my choice', close: 'Close', settings: 'Cookie settings', on: 'Always on', policy: 'Cookie policy', privacy: 'Privacy policy', necessary: 'Necessary', necessaryText: 'Remember this choice and keep the site working.', frame: 'This part comes from another company and may set cookies.', load: 'Show it', details: 'Details', cookie: 'Cookie', by: 'From', time: 'Kept for', why: 'What it does', saved: 'Your choice is saved.', works: 'The site works. Nothing else runs.', also: 'Also runs: ' },
    el: { title: 'Η επιλογή σας για τα cookies', text: 'Τα απαραίτητα cookies κρατούν το site σε λειτουργία. Τα υπόλοιπα τρέχουν μόνο αν πείτε ναι.', all: 'Αποδοχή όλων', none: 'Μόνο απαραίτητα', choose: 'Επιλογή', save: 'Αποθήκευση επιλογής', close: 'Κλείσιμο', settings: 'Ρυθμίσεις cookies', on: 'Πάντα ενεργά', policy: 'Πολιτική cookies', privacy: 'Πολιτική απορρήτου', necessary: 'Απαραίτητα', necessaryText: 'Θυμούνται αυτή την επιλογή και κρατούν το site σε λειτουργία.', frame: 'Αυτό το κομμάτι έρχεται από άλλη εταιρεία και μπορεί να βάλει cookies.', load: 'Εμφάνιση', details: 'Λεπτομέρειες', cookie: 'Cookie', by: 'Από', time: 'Διάρκεια', why: 'Τι κάνει', saved: 'Η επιλογή σας αποθηκεύτηκε.', works: 'Το site λειτουργεί. Τίποτε άλλο δεν τρέχει.', also: 'Τρέχουν και: ' }
  };
  const C = Object.assign({ key: 'cookie-consent', version: '1', days: 180, look: 'bar', store: true, delay: 0, badge: false, saved: true, settings: 'list', ask: 'banner', policy: '/cookie-policy', privacy: '/privacy', categories: [] }, window.CONSENT);
  const lang = (C.lang || document.documentElement.lang || 'en').slice(0, 2), t = Object.assign({}, T[lang] || T.en, C.texts && C.texts[lang]);
  const ids = C.categories.map(c => c.id), word = v => v && typeof v === 'object' ? v[lang] || v.en || Object.values(v)[0] : v || '';
  let memory = null, banner, dialog, back, note, timer;
  const switches = ['inline', 'grid', 'steps', 'sheet'].includes(C.look);

  const read = () => {
    let s = memory;
    if (C.store) try { s = JSON.parse(localStorage.getItem(C.key)) || s; } catch { /* storage closed: this visit only */ }
    return s && s.version === C.version && s.choice && Date.now() - s.time < C.days * 864e5 ? s : null;
  };
  const allowed = id => id === 'necessary' || !!(read() && read().choice[id] === true);

  const wipe = names => document.cookie.split(';').map(c => c.split('=')[0].trim()).filter(n => n && names.some(p => p instanceof RegExp ? p.test(n) : p === n)).forEach(n => {
    const parts = location.hostname.split('.'), hosts = [''];
    for (let i = 0; i < parts.length - 1; i++) hosts.push('; domain=.' + parts.slice(i).join('.'));
    hosts.forEach(h => { document.cookie = n + '=; Max-Age=0; path=/' + h; });
  });

  const release = () => {
    document.querySelectorAll('script[type="text/plain"][data-consent]').forEach(s => {
      if (!allowed(s.dataset.consent)) return;
      const n = document.createElement('script');
      for (const a of s.attributes) if (!/^(type|data-consent|data-src)$/.test(a.name)) n.setAttribute(a.name, a.value);
      if (s.nonce) n.nonce = s.nonce;
      if (s.dataset.src) { n.async = false; n.src = s.dataset.src; } else n.textContent = s.textContent;
      s.replaceWith(n);
    });
    document.querySelectorAll('[data-consent-frame]').forEach(b => {
      const id = b.dataset.consentFrame;
      if (allowed(id)) { if (!b.querySelector('iframe')) b.replaceChildren(el('iframe', { src: b.dataset.src, title: b.dataset.title || '', loading: 'lazy' })); return; }
      if (b.querySelector('button')) return;
      const go = el('button', { type: 'button', className: 'cc-btn' }, t.load);
      go.onclick = () => set(Object.assign({}, read() && read().choice, { [id]: true }), 'frame');
      b.replaceChildren(el('div', { className: 'cc-ask' }, el('p', {}, t.frame), go));
    });
  };

  const set = (choice, source) => {
    const old = read(), clean = Object.fromEntries(ids.map(i => [i, choice[i] === true]));
    const gone = ids.filter(i => old && old.choice[i] && !clean[i]);
    memory = { version: C.version, time: Date.now(), choice: clean };
    if (C.store) try { localStorage.setItem(C.key, JSON.stringify(memory)); } catch { /* kept in memory */ }
    C.categories.filter(c => !clean[c.id] && c.cookies).forEach(c => wipe(c.cookies));
    document.dispatchEvent(new CustomEvent('consent:change', { detail: { choice: clean, version: C.version, source, withdrawn: gone } }));
    hide();
    if (gone.length && C.store) return setTimeout(() => location.reload(), 60);   // a script that already runs cannot be stopped in any other way
    release();
    if (note && source !== 'frame') { note.textContent = t.saved; clearTimeout(timer); timer = setTimeout(() => { note.textContent = ''; }, 3200); }
  };
  const every = v => Object.fromEntries(ids.map(i => [i, v]));
  const btn = (text, run, kind = '') => el('button', { type: 'button', className: 'cc-btn ' + kind, onclick: run }, text);
  const links = () => el('p', { className: 'cc-links' }, el('a', { href: C.policy }, t.policy), ' ', el('a', { href: C.privacy }, t.privacy));

  // one switch; the same in the banner and in the settings
  const toggle = (where, id, name, lock) => {
    const box = el('input', { type: 'checkbox', id: where + id, disabled: !!lock, checked: !!lock });
    box.setAttribute('role', 'switch');
    return el('label', { htmlFor: where + id, className: 'cc-switch' }, el('b', {}, name), lock ? el('small', {}, t.on) : null, box);
  };
  const picked = where => Object.fromEntries(ids.map(i => [i, document.getElementById(where + i).checked]));
  const COOKIE = '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" aria-hidden="true"><path d="M31 7a25 25 0 1 0 26 26 8 8 0 0 1-9-6 9 9 0 0 1-11-9 9 9 0 0 1-6-11z"/><g fill="currentColor" stroke="none"><circle cx="23" cy="24" r="3"/><circle cx="20" cy="38" r="2.6"/><circle cx="33" cy="34" r="3.2"/><circle cx="43" cy="42" r="2.6"/><circle cx="31" cy="48" r="2.6"/></g></svg>';

  const GEAR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.6"/><circle cx="8" cy="17" r="2.6"/></svg>';

  const show = () => {
    if (!banner) {
      const inline = C.look === 'inline', steps = C.look === 'steps', art = el('div', { className: 'cc-art' });
      const picture = C.look === 'split' && getComputedStyle(document.documentElement).getPropertyValue('--cc-picture').trim();
      if (C.look === 'band' && C.brand) art.append(el('span', {}, C.brand));
      if (C.logo) art.prepend(el('img', { src: C.logo.src, alt: C.logo.alt || '', width: C.logo.width || 56, height: C.logo.height || 56 }));
      else if (inline || C.look === 'capsule' || (C.look === 'split' && !picture)) art.innerHTML = COOKIE;
      const save = btn(t.save, () => set(picked('cc-b-'), 'banner'), 'cc-quiet');
      const choose = btn(t.choose, () => {
        if (!steps) return open();
        banner.classList.add('cc-more'); choose.replaceWith(save); document.getElementById('cc-b-' + ids[0]).focus();   // the same card grows, nothing new opens
      }, 'cc-quiet');
      if (C.look === 'mini') { choose.innerHTML = GEAR; choose.setAttribute('aria-label', t.choose); choose.title = t.choose; }
      const none = btn(t.none, () => set(every(false), 'banner')), yes = btn(t.all, () => set(every(true), 'banner'));
      if (C.look === 'choice') { none.append(' ', el('small', {}, t.works)); yes.append(' ', el('small', {}, t.also + C.categories.map(c => word(c.name).toLowerCase()).join(', ') + '.')); }   // each answer says what follows from it
      banner = el('section', { className: 'cc-banner cc-' + C.look, 'aria-labelledby': 'cc-title' }, art.childNodes.length || picture ? art : null,
        el('div', { className: 'cc-words' }, el('h2', { id: 'cc-title' }, t.title), el('p', {}, t.text), links(),
          switches ? el('div', { className: 'cc-inline' }, toggle('cc-b-', 'necessary', t.necessary, true), C.look === 'sheet' ? el('p', {}, t.necessaryText) : null, ...C.categories.flatMap(c => [toggle('cc-b-', c.id, word(c.name)), C.look === 'sheet' ? el('p', {}, word(c.text)) : null]), btn(t.details, () => open(), 'cc-link')) : null),
        el('div', { className: 'cc-row' }, none, yes,
          switches && !steps ? save : choose));
      banner.addEventListener('keydown', e => { if (e.key === 'Escape') set(every(false), 'banner'); });   // only when the focus is inside, so Esc still closes other things
      document.body.prepend(banner);                                                                     // first in the keyboard order, wherever it is drawn
    }
    banner.hidden = false;
    document.documentElement.classList.add('cc-open');
  };
  const hide = () => { if (banner) banner.hidden = true; if (dialog && dialog.open) dialog.close(); document.documentElement.classList.remove('cc-open'); };

  const open = () => {
    if (!dialog) {
      const table = list => el('div', { className: 'cc-table' }, el('table', {}, el('thead', {}, el('tr', {}, ...[t.cookie, t.by, t.time, t.why].map(h => el('th', { scope: 'col' }, h)))), el('tbody', {}, ...list.map(c => el('tr', {}, ...[c.name, c.by, c.time, c.why].map(v => el('td', {}, word(v))))))));
      const all = [['necessary', t.necessary, t.necessaryText, true, C.necessary], ...C.categories.map(c => [c.id, word(c.name), word(c.text), false, c.list])];
      const tabs = () => {   // names at the side with the number of cookies; on a narrow screen all parts stand under each other
        const list = el('div', { className: 'cc-tablist', role: 'tablist', 'aria-orientation': 'vertical', 'aria-labelledby': 'cc-set' }), parts = [];
        const pick = (n, focus) => [...list.children].forEach((b, i) => { b.setAttribute('aria-selected', i === n); b.tabIndex = i === n ? 0 : -1; parts[i].classList.toggle('cc-off', i !== n); if (i === n && focus) b.focus(); });
        all.forEach(([id, name, text, lock, items], n) => {
          const b = el('button', { type: 'button', role: 'tab', id: 'cc-t-' + id, 'aria-controls': 'cc-p-' + id, onclick: () => pick(n) }, name, items && items.length ? el('small', {}, ' (' + items.length + ')') : null);
          b.addEventListener('keydown', e => { const k = { ArrowDown: n + 1, ArrowUp: n - 1, Home: 0, End: all.length - 1 }[e.key]; if (k !== undefined) { e.preventDefault(); pick((k + all.length) % all.length, true); } });
          list.append(b);
          parts.push(el('div', { className: 'cc-part', role: 'tabpanel', id: 'cc-p-' + id, 'aria-labelledby': 'cc-t-' + id }, toggle('cc-', id, name, lock), el('p', { id: 'cc-d-' + id }, text), items && items.length ? table(items) : null));
        });
        pick(0);
        return el('div', { className: 'cc-tabs' }, list, el('div', { className: 'cc-parts' }, ...parts));
      };
      const row = ([id, name, text, lock, list]) => el('li', {}, toggle('cc-', id, name, lock), el('p', { id: 'cc-d-' + id }, text), list && list.length ? el('details', {}, el('summary', {}, t.details),
        table(list)) : null);
      dialog = el('dialog', { className: 'cc-dialog cc-of-' + C.look, 'aria-labelledby': 'cc-set' }, el('div', { className: 'cc-head' }, el('h2', { id: 'cc-set' }, t.settings), btn(t.close, () => dialog.close(), 'cc-quiet')),
        C.settings === 'tabs' ? tabs() : el('ul', {}, ...all.map(row)), links(),
        el('div', { className: 'cc-row' }, btn(t.none, () => set(every(false), 'settings')), btn(t.all, () => set(every(true), 'settings')), btn(t.save, () => set(picked('cc-'), 'settings'), 'cc-quiet')));
      dialog.addEventListener('close', () => { if (!read() && C.ask !== 'place') show(); if (back && back.isConnected && back.offsetParent) back.focus(); });
      ['necessary', ...ids].forEach(i => dialog.querySelector('#cc-' + i).setAttribute('aria-describedby', 'cc-d-' + i));
      document.body.append(dialog);
    }
    back = document.activeElement;
    const draft = !read() && switches && banner ? picked('cc-b-') : null;   // keep what was switched in the banner
    ids.forEach(i => { document.getElementById('cc-' + i).checked = draft ? draft[i] : allowed(i); });
    if (!dialog.open) dialog.showModal();
  };

  window.Consent = { allowed, open, refresh: release, get: () => read() && Object.assign({}, read().choice), set: c => set(c, 'page') };
  const start = () => {
    document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-consent-open]'); if (b) { e.preventDefault(); open(); } });
    if (C.badge) { const b = btn('', null, 'cc-badge'); b.innerHTML = COOKIE; b.setAttribute('aria-label', t.settings); b.title = t.settings; b.setAttribute('data-consent-open', ''); document.body.append(b); }
    if (C.saved) document.body.append(note = el('p', { className: 'cc-note', role: 'status' }));
    release();
    if (!read() && C.ask !== 'place') setTimeout(() => { if (!read()) show(); }, C.delay);   // nothing optional runs during the wait either
  };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', start) : start();
})();
