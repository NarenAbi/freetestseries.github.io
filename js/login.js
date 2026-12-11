(function () {
  const params = new URLSearchParams(location.search);
  const next = Auth.safeNext(params.get("next"));
  const $ = (id) => document.getElementById(id);

  if (!Auth.enabled) {
    $("login-on").classList.add("hidden");
    $("login-off").classList.remove("hidden");
    return;
  }

  // Already signed in? Go straight on.
  Auth.ready.then((u) => { if (u) location.replace(next); });

  let mode = "in";
  const msg = $("form-msg");
  function say(text, ok) { msg.textContent = text || ""; msg.classList.toggle("ok", !!ok); }
  function busy(on) {
    ["btn-submit", "btn-google", "btn-forgot"].forEach((id) => { $(id).disabled = on; });
    $("btn-submit").textContent = on ? "Please wait…" : (mode === "in" ? "Sign in" : "Create account");
  }

  function setMode(m) {
    mode = m;
    $("tab-in").classList.toggle("active", m === "in");
    $("tab-up").classList.toggle("active", m === "up");
    $("tab-in").setAttribute("aria-selected", m === "in");
    $("tab-up").setAttribute("aria-selected", m === "up");
    $("f-name").classList.toggle("hidden", m !== "up");
    $("btn-forgot").classList.toggle("hidden", m !== "in");
    $("in-pass").autocomplete = m === "up" ? "new-password" : "current-password";
    $("btn-submit").textContent = m === "in" ? "Sign in" : "Create account";
    say("");
  }
  $("tab-in").addEventListener("click", () => setMode("in"));
  $("tab-up").addEventListener("click", () => setMode("up"));

  $("btn-google").addEventListener("click", async () => {
    say(""); busy(true);
    try {
      const u = await Auth.signInGoogle();
      if (u) location.replace(next);
    } catch (e) { say(Auth.message(e)); }
    busy(false);
  });

  $("login-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = $("in-name").value.trim();
    const email = $("in-email").value.trim();
    const pass = $("in-pass").value;
    if (mode === "up" && !name) return say("Please enter your name.");
    if (!email) return say("Please enter your email.");
    if (pass.length < 6) return say("Password must be at least 6 characters.");
    say(""); busy(true);
    try {
      if (mode === "up") await Auth.signUpEmail(name, email, pass);
      else await Auth.signInEmail(email, pass);
      location.replace(next);
    } catch (err) { say(Auth.message(err)); busy(false); }
  });

  $("btn-forgot").addEventListener("click", async () => {
    const email = $("in-email").value.trim();
    if (!email) return say("Type your email above, then tap “Forgot password?” again.");
    busy(true);
    try {
      await Auth.resetPassword(email);
      say("Password reset link sent. Check your email (and the spam folder).", true);
    } catch (err) { say(Auth.message(err)); }
    busy(false);
  });
})();
