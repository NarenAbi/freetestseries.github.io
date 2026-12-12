// Shared helpers for the notes pages: signed-in user chip and "revised" ticks.
window.NotesKit = (function () {
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const uid = () => (window.Auth && Auth.user ? Auth.user.uid : "local");
  const key = (slug) => `ets:revised:${uid()}:${slug}`;

  function revised(slug) {
    try { return new Set(JSON.parse(localStorage.getItem(key(slug)) || "[]")); } catch (e) { return new Set(); }
  }
  function setRevised(slug, set) {
    try { localStorage.setItem(key(slug), JSON.stringify([...set])); } catch (e) { /* storage blocked */ }
  }

  function showUser(u) {
    if (!u) return;
    const name = Auth.displayName(u);
    document.getElementById("user-name").textContent = name;
    document.getElementById("user-avatar").textContent = name.trim().charAt(0).toUpperCase() || "S";
    document.getElementById("user-chip").classList.remove("hidden");
    document.getElementById("btn-logout").addEventListener("click", () => Auth.signOut());
  }

  function fmtDate(d) {
    const t = new Date(d + "T00:00:00");
    return isNaN(t) ? "" : t.toLocaleDateString(undefined, { day: "numeric", month: "short", year: "numeric" });
  }

  return { esc, revised, setRevised, showUser, fmtDate };
})();
