// Small wrapper around localStorage (attempt history + in-progress tests).
window.Store = (function () {
  const ATTEMPTS = "ets:attempts";
  const PROGRESS = "ets:progress:";

  function read(key, fallback) {
    try {
      const v = localStorage.getItem(key);
      return v ? JSON.parse(v) : fallback;
    } catch (e) {
      return fallback;
    }
  }
  function write(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* storage full or blocked */ }
  }

  return {
    attempts: () => read(ATTEMPTS, []),
    addAttempt(a) {
      const list = read(ATTEMPTS, []);
      list.unshift(a);
      write(ATTEMPTS, list.slice(0, 50));
    },
    getAttempt: (at) => read(ATTEMPTS, []).find((a) => String(a.at) === String(at)),
    progress: (id) => read(PROGRESS + id, null),
    saveProgress: (id, p) => write(PROGRESS + id, p),
    clearProgress: (id) => { try { localStorage.removeItem(PROGRESS + id); } catch (e) {} }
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
