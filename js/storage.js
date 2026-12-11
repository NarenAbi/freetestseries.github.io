// Attempt history and in-progress tests.
// Signed in: attempts are saved to the student's own Firestore records (users/{uid}/attempts),
// so they are available on any device. Not signed in / login off: kept in this browser only.
window.Store = (function () {
  const LOCAL_ATTEMPTS = "ets:attempts";     // browser-only history (login off, or before first login)
  const PENDING = "ets:pending:";            // attempts waiting to be uploaded, per student
  const PROGRESS = "ets:progress:";          // unfinished tests, per student and test

  function read(key, fallback) {
    try { const v = localStorage.getItem(key); return v ? JSON.parse(v) : fallback; } catch (e) { return fallback; }
  }
  function write(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* storage full or blocked */ }
  }
  function remove(key) { try { localStorage.removeItem(key); } catch (e) {} }

  const uid = () => (window.Auth && Auth.user ? Auth.user.uid : "");
  const cloud = () => !!(window.Auth && Auth.enabled && Auth.user && Auth.db);
  const col = () => Auth.db.collection("users").doc(uid()).collection("attempts");
  const progressKey = (id) => PROGRESS + (uid() ? uid() + ":" : "") + id;

  // Upload attempts that were saved while offline, and (once) any browser-only history from before login.
  async function sync() {
    if (!cloud()) return;
    const pendingKey = PENDING + uid();
    let pending = read(pendingKey, []);
    const legacy = read(LOCAL_ATTEMPTS, []);
    if (legacy.length) { pending = pending.concat(legacy); write(pendingKey, pending); remove(LOCAL_ATTEMPTS); }
    const left = [];
    for (const a of pending) {
      try { await col().doc(String(a.at)).set(a); } catch (e) { left.push(a); }
    }
    write(pendingKey, left);
  }

  return {
    sync,

    async attempts() {
      if (!cloud()) return read(LOCAL_ATTEMPTS, []);
      const pending = read(PENDING + uid(), []);
      try {
        const snap = await col().orderBy("at", "desc").limit(200).get();
        const list = snap.docs.map((d) => d.data());
        const seen = new Set(list.map((a) => a.at));
        return pending.filter((a) => !seen.has(a.at)).concat(list).sort((x, y) => y.at - x.at);
      } catch (e) {
        return pending;
      }
    },

    async addAttempt(a) {
      if (!cloud()) {
        const list = read(LOCAL_ATTEMPTS, []);
        list.unshift(a);
        write(LOCAL_ATTEMPTS, list.slice(0, 100));
        return;
      }
      const pendingKey = PENDING + uid();
      write(pendingKey, read(pendingKey, []).concat([a]));   // safe copy until the upload succeeds
      try {
        await col().doc(String(a.at)).set(a);
        write(pendingKey, read(pendingKey, []).filter((p) => p.at !== a.at));
      } catch (e) { /* stays pending; uploaded on the next visit */ }
    },

    async getAttempt(at) {
      const match = (a) => String(a.at) === String(at);
      if (!cloud()) return read(LOCAL_ATTEMPTS, []).find(match);
      const p = read(PENDING + uid(), []).find(match);
      if (p) return p;
      try {
        const d = await col().doc(String(at)).get();
        return d.exists ? d.data() : undefined;
      } catch (e) { return undefined; }
    },

    progress: (id) => read(progressKey(id), null),
    saveProgress: (id, p) => write(progressKey(id), p),
    clearProgress: (id) => remove(progressKey(id))
  };
})();

window.fmtTime = function (sec) {
  sec = Math.max(0, Math.round(sec));
  const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
  const pad = (n) => String(n).padStart(2, "0");
  return h ? `${h}:${pad(m)}:${pad(s)}` : `${pad(m)}:${pad(s)}`;
};

window.esc = function (s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
};
