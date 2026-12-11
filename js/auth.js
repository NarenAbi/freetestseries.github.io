// Student login (Firebase Authentication) and cloud database (Firestore).
// If js/firebase-config.js has no apiKey, login is switched off and the site works as before.
window.Auth = (function () {
  const cfg = window.FIREBASE_CONFIG || {};
  const enabled = !!(cfg.apiKey && cfg.projectId && window.firebase);
  let auth = null, db = null, user = null;

  if (enabled) {
    firebase.initializeApp(cfg);
    auth = firebase.auth();
    db = firebase.firestore();
    // Local testing only: ?emulator=1 on localhost talks to the Firebase emulators.
    const local = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
    try {
      if (local && new URLSearchParams(location.search).get("emulator") === "1") sessionStorage.setItem("ets:emu", "1");
      if (local && sessionStorage.getItem("ets:emu") === "1") {
        auth.useEmulator("http://127.0.0.1:9099", { disableWarnings: true });
        db.useEmulator("127.0.0.1", 8080);
      }
    } catch (e) { /* sessionStorage blocked */ }
  }

  // Resolves once Firebase knows whether someone is signed in (null when not, or when login is off).
  const ready = new Promise((resolve) => {
    if (!enabled) return resolve(null);
    const stop = auth.onAuthStateChanged((u) => { user = u; stop(); resolve(u); });
  });
  if (enabled) auth.onAuthStateChanged((u) => { user = u; });

  function currentPage() {
    return (location.pathname.split("/").pop() || "index.html") + location.search;
  }

  // Sends visitors who are not signed in to the login page, then back here afterwards.
  function requireLogin() {
    return ready.then((u) => {
      if (enabled && !u) {
        location.replace("login.html?next=" + encodeURIComponent(currentPage()));
        return new Promise(() => {}); // stop the page from continuing
      }
      return u;
    });
  }

  // Only allow redirects to our own pages (e.g. "test.html?id=x"), never to other sites.
  function safeNext(next) {
    return next && /^[a-z0-9-]+\.html(\?[A-Za-z0-9=&%._-]*)?$/.test(next) ? next : "index.html";
  }

  function displayName(u) {
    u = u || user;
    if (!u) return "";
    return u.displayName || (u.email ? u.email.split("@")[0] : "Student");
  }

  async function saveProfile(u, name) {
    if (!db || !u) return;
    try {
      await db.collection("users").doc(u.uid).set({
        name: name || displayName(u),
        email: u.email || "",
        lastLoginAt: firebase.firestore.FieldValue.serverTimestamp()
      }, { merge: true });
    } catch (e) { /* profile is optional */ }
  }

  async function signInGoogle() {
    const provider = new firebase.auth.GoogleAuthProvider();
    provider.setCustomParameters({ prompt: "select_account" });
    try {
      const r = await auth.signInWithPopup(provider);
      await saveProfile(r.user);
      return r.user;
    } catch (e) {
      if (e && (e.code === "auth/popup-blocked" || e.code === "auth/operation-not-supported-in-this-environment")) {
        await auth.signInWithRedirect(provider);
        return null;
      }
      throw e;
    }
  }

  async function signInEmail(email, password) {
    const r = await auth.signInWithEmailAndPassword(email, password);
    await saveProfile(r.user);
    return r.user;
  }

  async function signUpEmail(name, email, password) {
    const r = await auth.createUserWithEmailAndPassword(email, password);
    await r.user.updateProfile({ displayName: name });
    await saveProfile(r.user, name);
    return r.user;
  }

  function resetPassword(email) { return auth.sendPasswordResetEmail(email); }

  async function signOut() {
    if (auth) await auth.signOut();
    location.replace("login.html");
  }

  // Friendly messages for the most common Firebase errors.
  function message(e) {
    const code = (e && e.code) || "";
    const map = {
      "auth/invalid-email": "Please enter a valid email address.",
      "auth/missing-password": "Please enter your password.",
      "auth/invalid-credential": "Email or password is incorrect.",
      "auth/invalid-login-credentials": "Email or password is incorrect.",
      "auth/wrong-password": "Email or password is incorrect.",
      "auth/user-not-found": "No account found with this email. Create an account first.",
      "auth/email-already-in-use": "An account already exists with this email. Please sign in.",
      "auth/weak-password": "Password must be at least 6 characters.",
      "auth/too-many-requests": "Too many attempts. Please wait a few minutes and try again.",
      "auth/network-request-failed": "No internet connection. Check your network and try again.",
      "auth/popup-closed-by-user": "Google sign-in was closed before finishing.",
      "auth/cancelled-popup-request": "Google sign-in was closed before finishing.",
      "auth/unauthorized-domain": "This website address is not yet allowed in Firebase (Authentication → Settings → Authorized domains)."
    };
    return map[code] || "Something went wrong. Please try again.";
  }

  return {
    enabled, ready, requireLogin, safeNext, displayName, signInGoogle, signInEmail, signUpEmail,
    resetPassword, signOut, message,
    get user() { return user; },
    get db() { return db; }
  };
})();
