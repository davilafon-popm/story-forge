// Design → tracker bridge, tracker side (Jira Cloud, Claude in Chrome only).
// Inject the WHOLE file with the page-script tool in a tab of the ticket, on the tracker's own
// site, with the user's session. Images travel from the design tab to this tab with postMessage
// and are uploaded as attachments: they never touch the disk, the conversation or a file picker.
//
// Use (one call per line):
//   __bridgeButton("https://www.figma.com/design/<KEY>/?node-id=<section>")
//        -> adds a button; Claude presses it with a REAL click (computer left_click), because
//           Chrome blocks window.open without a user gesture. The design opens with an opener.
//   (in the design tab: browser_export_helpers.js, __batch(list), __bridge(location.origin of this tab), __sendAll())
//   __received()                       -> [{name, size, sha, error}] arrived from the design tab
//   await __upload("ABC-123", ["01-login.png", ...])
//        -> {ok, uploaded, skipped, missing, errors}; never uploads a name the ticket already has
//   await __verify("ABC-123")          -> {ok, attachments, media, duplicates, components, status}
//   __bridgeRemove()                   -> removes the injected button
// Rule: every reporting function returns `ok`. If ok is false, the step is NOT done; do not report
// success to the user without ok:true from __verify.
//
// Security: only messages from DESIGN_ORIGIN are accepted, only names like NN-description.png, and
// only real PNG files (signature check). Other origins and names are ignored or rejected.
(() => {
  const DESIGN_ORIGIN = 'https://www.figma.com';
  const NAME = /^\d{2}[a-z]?-[a-z0-9-]+\.png$/;
  window.__arrived = window.__arrived || {};

  const sha = async (blob) => {
    const h = await crypto.subtle.digest('SHA-256', await blob.arrayBuffer());
    return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
  };
  const isPNG = async (blob) => {
    const b = new Uint8Array(await blob.slice(0, 8).arrayBuffer());
    return b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47;
  };

  if (!window.__bridgeListening) {
    window.addEventListener('message', async (e) => {
      if (e.origin !== DESIGN_ORIGIN) return;
      const d = e.data;
      if (!d || d.sf !== 1 || !(d.blob instanceof Blob)) return;
      if (!NAME.test(d.name || '')) { window.__arrived['REJECTED ' + d.name] = { error: 'invalid name' }; return; }
      if (!(await isPNG(d.blob))) { window.__arrived[d.name] = { error: 'not a PNG' }; return; }
      window.__arrived[d.name] = { blob: d.blob, size: d.blob.size, sha: await sha(d.blob) };
    });
    window.__bridgeListening = true;
  }

  window.__bridgeButton = (designUrl) => {
    if (!designUrl.startsWith(DESIGN_ORIGIN + '/')) throw new Error('the link must be on ' + DESIGN_ORIGIN);
    let b = document.getElementById('sf-bridge');
    if (!b) {
      b = document.createElement('button');
      b.id = 'sf-bridge';
      b.textContent = 'Open design (story bridge)';
      b.style.cssText = 'position:fixed;top:8px;right:8px;z-index:2147483647;padding:10px 14px;background:#0c66e4;color:#fff;border:0;border-radius:6px;font:14px sans-serif';
      document.body.appendChild(b);
    }
    b.onclick = () => { window.__designWindow = window.open(designUrl, 'sf-design'); };
    const r = b.getBoundingClientRect();
    return { button: 'sf-bridge', x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), note: 'press it with a real click' };
  };

  window.__bridgeRemove = () => {
    const b = document.getElementById('sf-bridge');
    if (b) b.remove();
    return 'removed';
  };

  window.__received = () => Object.entries(window.__arrived).map(([name, v]) => ({ name, size: v.size, sha: v.sha, error: v.error }));

  const api = (path, opt = {}) => fetch(path, { ...opt, headers: { Accept: 'application/json', ...(opt.headers || {}) } });
  // Read JSON and fail with a clear message when the session expired or the ticket does not exist.
  const read = async (path) => {
    const r = await api(path);
    if (!r.ok) throw new Error('HTTP ' + r.status + ' on ' + path + (r.status === 401 || r.status === 403 ? ' (tracker session expired?)' : ''));
    return r.json();
  };

  window.__upload = async (key, names) => {
    const present = new Set(((await read(`/rest/api/3/issue/${key}?fields=attachment`)).fields.attachment || []).map((a) => a.filename));
    const report = { uploaded: [], skipped: [], missing: [], errors: [] };
    for (const n of names) {
      const v = window.__arrived[n];
      if (!v || !v.blob) { report.missing.push(n); continue; }
      if (present.has(n)) { report.skipped.push(n + ' (already on the ticket)'); continue; }
      const fd = new FormData();
      fd.append('file', new File([v.blob], n, { type: 'image/png' }));
      const r = await api(`/rest/api/3/issue/${key}/attachments`, { method: 'POST', headers: { 'X-Atlassian-Token': 'no-check' }, body: fd });
      if (r.ok) report.uploaded.push(n); else report.errors.push(n + ': HTTP ' + r.status);
    }
    report.ok = report.missing.length === 0 && report.errors.length === 0;
    return report;
  };

  window.__verify = async (key) => {
    const j = await read(`/rest/api/3/issue/${key}?fields=description,attachment,components,status`);
    const att = (j.fields.attachment || []).map((a) => a.filename);
    let media = 0;
    const walk = (n) => { if (!n) return; if (n.type === 'media') media++; (n.content || []).forEach(walk); };
    walk(j.fields.description);
    const duplicates = att.filter((x, i) => att.indexOf(x) !== i);
    // ok = every attachment is embedded once in the description and no attachment is repeated.
    return { ok: att.length === media && duplicates.length === 0, attachments: att.length, media, duplicates, components: (j.fields.components || []).map((c) => c.name), status: j.fields.status && j.fields.status.name };
  };

  return 'tracker bridge ready';
})();
