// Notes page 3D hero: "the knowledge generator".
// An open notebook keeps turning its pages; electric arcs rise from it into a big glowing bulb (the idea lighting up).
// Twelve subject orbs circle the bulb and send pulses of current into it, while formulas float up like sparks.
(function () {
  const box = document.getElementById("lib-visual");
  const canvas = document.getElementById("lib-canvas");
  if (!box || !canvas) return;
  function fallback() { box.classList.add("no-webgl"); }
  if (!window.THREE) return fallback();
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: (window.devicePixelRatio || 1) < 2, alpha: true, powerPreference: "low-power" }); } catch (e) { return fallback(); }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); visible = false; }, false);

  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(36, 1, 0.1, 100);
  const LOOK = new THREE.Vector3(0, 1.2, 0);

  // ---------- helpers ----------
  function canvasTex(w, h, paint) {
    const c = document.createElement("canvas"); c.width = w; c.height = h;
    paint(c.getContext("2d"), w, h);
    const t = new THREE.CanvasTexture(c); t.anisotropy = 4; return t;
  }
  const glowTex = canvasTex(128, 128, (g, w) => {
    const r = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
    r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(0.25, "rgba(255,255,255,.55)");
    r.addColorStop(0.6, "rgba(255,255,255,.12)"); r.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = r; g.fillRect(0, 0, w, w);
  });
  function glow(color, size, opacity) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color, transparent: true, opacity: opacity == null ? 1 : opacity, blending: THREE.AdditiveBlending, depthWrite: false }));
    s.scale.set(size, size, 1); return s;
  }
  function textSprite(text, color, h, font) {
    const tex = canvasTex(512, 128, (g, w, hh) => {
      g.font = font || "600 64px 'Segoe Print','Comic Sans MS','Bradley Hand',cursive";
      g.textAlign = "center"; g.textBaseline = "middle";
      g.shadowColor = color; g.shadowBlur = 18; g.fillStyle = color; g.fillText(text, w / 2, hh / 2);
      g.shadowBlur = 0; g.fillStyle = "#ffffff"; g.globalAlpha = 0.85; g.fillText(text, w / 2, hh / 2);
    });
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false }));
    s.scale.set(h * 4, h, 1); return s;
  }

  // ---------- lights ----------
  scene.add(new THREE.AmbientLight(0x8a96ff, 0.55));
  const bulbLight = new THREE.PointLight(0xffd27a, 2.6, 12, 1.5); bulbLight.position.set(0, 2.25, 0); scene.add(bulbLight);
  const cyan = new THREE.PointLight(0x19d3b7, 0.9, 30); cyan.position.set(5, 3, 5); scene.add(cyan);
  const coral = new THREE.PointLight(0xff7a59, 0.6, 30); coral.position.set(-5, 1, 4); scene.add(coral);
  const world = new THREE.Group(); scene.add(world);

  // ---------- the open notebook ----------
  const FORMULAS = [
    ["V = I R", "#2f54eb"], ["P = V I cos φ", "#c2410c"], ["Nₛ = 120 f / P", "#0f766e"], ["X_L = 2π f L", "#7c3aed"],
    ["E = 4.44 f N Φ", "#b91c1c"], ["ζ, ωₙ, Mp", "#0369a1"], ["Y = A·B + C", "#15803d"], ["V₀ = −(R_f/R₁)Vᵢ", "#a21caf"]
  ];
  function pageTex(seed) {
    return canvasTex(512, 640, (g, w, h) => {
      g.fillStyle = "#fffaf0"; g.fillRect(0, 0, w, h);
      g.strokeStyle = "rgba(59,130,246,.22)"; g.lineWidth = 2;
      for (let y = 70; y < h; y += 38) { g.beginPath(); g.moveTo(24, y); g.lineTo(w - 20, y); g.stroke(); }
      g.strokeStyle = "rgba(239,68,68,.45)"; g.beginPath(); g.moveTo(62, 0); g.lineTo(62, h); g.stroke();
      g.font = "700 40px 'Segoe Print','Comic Sans MS','Bradley Hand',cursive"; g.textBaseline = "alphabetic";
      for (let i = 0; i < 4; i++) {
        const [t, c] = FORMULAS[(seed * 3 + i) % FORMULAS.length];
        const y = 120 + i * 140;
        g.fillStyle = "rgba(250,204,21,.45)"; g.fillRect(78, y - 34, Math.min(w - 110, 26 * t.length), 44);
        g.fillStyle = c; g.fillText(t, 84, y);
        g.strokeStyle = "rgba(15,23,42,.35)"; g.lineWidth = 3;
        for (let k = 0; k < 2; k++) { g.beginPath(); g.moveTo(84, y + 36 + k * 30); g.lineTo(84 + 150 + ((seed + i + k) * 53) % 230, y + 36 + k * 30); g.stroke(); }
      }
    });
  }
  const book = new THREE.Group(); world.add(book);
  const PW = 1.45, PH = 1.8;
  const coverMat = new THREE.MeshStandardMaterial({ color: 0x0f766e, roughness: 0.6, metalness: 0.2, emissive: 0x053b33, emissiveIntensity: 0.4 });
  const cover = new THREE.Mesh(new THREE.BoxGeometry(PW * 2 + 0.16, 0.06, PH + 0.12), coverMat); cover.position.y = -0.05; book.add(cover);
  const blockMat = new THREE.MeshStandardMaterial({ color: 0xf5efe0, roughness: 0.9 });
  const pagesL = [pageTex(1), pageTex(2)], pagesR = [pageTex(3), pageTex(4)];
  function half(side, tex) {
    const g = new THREE.Group();
    const block = new THREE.Mesh(new THREE.BoxGeometry(PW, 0.08, PH), blockMat); block.position.set(side * PW / 2, 0, 0); g.add(block);
    const top = new THREE.Mesh(new THREE.PlaneGeometry(PW, PH), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85 }));
    top.rotation.x = -Math.PI / 2; top.position.set(side * PW / 2, 0.041, 0); g.add(top);
    g.rotation.z = side * 0.1; book.add(g); return top;
  }
  const leftTop = half(-1, pagesL[0]), rightTop = half(1, pagesR[0]);
  // the turning page: hinged at the spine, printed on both sides
  const hinge = new THREE.Group(); hinge.position.y = 0.05; book.add(hinge);
  const flipFront = new THREE.Mesh(new THREE.PlaneGeometry(PW, PH), new THREE.MeshStandardMaterial({ map: pagesR[1], roughness: 0.85, side: THREE.FrontSide }));
  const flipBack = new THREE.Mesh(new THREE.PlaneGeometry(PW, PH), new THREE.MeshStandardMaterial({ map: pagesL[1], roughness: 0.85, side: THREE.FrontSide }));
  flipFront.rotation.x = -Math.PI / 2; flipFront.position.x = PW / 2;
  flipBack.rotation.x = Math.PI / 2; flipBack.rotation.z = Math.PI; flipBack.position.x = PW / 2; flipBack.position.y = -0.002;
  hinge.add(flipFront, flipBack);
  book.rotation.x = 0.18; book.position.y = 0;
  const bookGlow = glow(0x3ee6c8, 4.2, 0.35); bookGlow.position.y = 0.1; world.add(bookGlow);

  // ---------- the glowing bulb ----------
  const bulb = new THREE.Group(); bulb.position.y = 2.25; world.add(bulb);
  const glass = new THREE.Mesh(new THREE.SphereGeometry(0.62, 48, 32),
    new THREE.MeshStandardMaterial({ color: 0xfff3c4, transparent: true, opacity: 0.22, roughness: 0.05, metalness: 0.1, emissive: 0xffc94d, emissiveIntensity: 0.25, depthWrite: false }));
  bulb.add(glass);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.36, 0.34, 32, 1, true),
    new THREE.MeshStandardMaterial({ color: 0xfff3c4, transparent: true, opacity: 0.22, roughness: 0.05, emissive: 0xffc94d, emissiveIntensity: 0.2, depthWrite: false, side: THREE.DoubleSide }));
  neck.position.y = -0.62; bulb.add(neck);
  const metal = new THREE.MeshStandardMaterial({ color: 0xb8c2d6, metalness: 0.9, roughness: 0.3 });
  for (let i = 0; i < 4; i++) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.255 - i * 0.012, 0.035, 10, 32), metal);
    ring.rotation.x = Math.PI / 2; ring.position.y = -0.82 - i * 0.075; bulb.add(ring);
  }
  const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.1, 0.12, 24), new THREE.MeshStandardMaterial({ color: 0x1f2937, roughness: 0.6 }));
  tip.position.y = -1.13; bulb.add(tip);
  // coiled filament
  const pts = [];
  for (let i = 0; i <= 160; i++) {
    const t = i / 160, a = t * Math.PI * 14;
    pts.push(new THREE.Vector3(-0.3 + 0.6 * t, 0.02 + Math.sin(t * Math.PI) * 0.12 + Math.sin(a) * 0.035, Math.cos(a) * 0.035));
  }
  const filMat = new THREE.MeshBasicMaterial({ color: 0xffe08a });
  const filament = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 220, 0.012, 6), filMat); bulb.add(filament);
  [-0.3, 0.3].forEach((x) => {
    const wire = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.6, 6), new THREE.MeshBasicMaterial({ color: 0xcbd5e1 }));
    wire.position.set(x * 0.8, -0.28, 0); wire.rotation.z = x > 0 ? -0.12 : 0.12; bulb.add(wire);
  });
  const halo = glow(0xffd27a, 3.6, 0.85); bulb.add(halo);
  const core = glow(0xffffff, 1.0, 0.95); core.position.y = 0.04; bulb.add(core);

  // ---------- electric arcs from the book to the bulb ----------
  const ARC_N = 22;
  const arcs = [0x9ad8ff, 0x3ee6c8, 0xc4b5fd].map((c) => {
    const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(ARC_N * 3), 3));
    const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending }));
    world.add(line); return line;
  });
  function zap(line, k) {
    const p = line.geometry.attributes.position.array;
    const sx = (Math.random() - 0.5) * 1.6, sz = (Math.random() - 0.5) * 0.9;
    for (let i = 0; i < ARC_N; i++) {
      const t = i / (ARC_N - 1);
      const j = Math.sin(t * Math.PI) * 0.22;
      p[i * 3] = sx * (1 - t) + (Math.random() - 0.5) * j;
      p[i * 3 + 1] = 0.15 + t * 0.95 + (Math.random() - 0.5) * 0.04;
      p[i * 3 + 2] = sz * (1 - t) + (Math.random() - 0.5) * j;
    }
    line.geometry.attributes.position.needsUpdate = true;
    line.material.opacity = 0.35 + Math.random() * 0.65;
  }

  // ---------- twelve subject orbs on a tilted ring ----------
  const SUBJECTS = [
    ["Circuits", 0x3ee6c8], ["EM Fields", 0x6aa8ff], ["Machines", 0xffd24d], ["Power Systems", 0xff6b6b],
    ["Control", 0xc49bff], ["Measurements", 0x7ee36a], ["Analog", 0x3ee6c8], ["Digital", 0x6aa8ff],
    ["Power Electronics", 0xffd24d], ["Microprocessors", 0xff6b6b], ["Communication", 0xc49bff], ["Renewable", 0x7ee36a]
  ];
  const ring = new THREE.Group(); ring.position.y = 1.35; ring.rotation.x = 0.32; world.add(ring);
  const R = 2.55;
  const orbs = SUBJECTS.map(([name, col], i) => {
    const a = (i / SUBJECTS.length) * Math.PI * 2;
    const g = new THREE.Group(); g.position.set(Math.cos(a) * R, 0, Math.sin(a) * R);
    const ball = new THREE.Mesh(new THREE.SphereGeometry(0.12, 24, 16), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9, roughness: 0.3 }));
    g.add(ball); g.add(glow(col, 0.7, 0.8));
    const label = textSprite(name, "#" + col.toString(16).padStart(6, "0"), 0.27, "700 58px Inter, 'Segoe UI', Arial, sans-serif"); label.position.y = 0.26; g.add(label);
    ring.add(g);
    // a current pulse that runs from the orb to the bulb
    const pulse = glow(col, 0.32, 0.95); world.add(pulse);
    return { g, pulse, phase: i / SUBJECTS.length };
  });
  const track = new THREE.Mesh(new THREE.TorusGeometry(R, 0.008, 6, 180), new THREE.MeshBasicMaterial({ color: 0x6aa8ff, transparent: true, opacity: 0.35 }));
  track.rotation.x = Math.PI / 2; ring.add(track);

  // ---------- floating formula sparks ----------
  const FLOAT = ["V = IR", "P = I²R", "f = 1/T", "Φ = BA", "τ = RC", "ω = 2πf", "Q = CV", "η = Pₒ/Pᵢ", "E = mc²", "A·Ā = 0"];
  const floats = FLOAT.map((t, i) => {
    const s = textSprite(t, ["#ffd24d", "#3ee6c8", "#c49bff", "#6aa8ff", "#ff9f80"][i % 5], 0.22);
    s.userData = { a: (i / FLOAT.length) * Math.PI * 2, r: 1.6 + (i % 3) * 0.55, y: Math.random() * 3.2, v: 0.18 + Math.random() * 0.12 };
    world.add(s); return s;
  });
  // sparkles
  const SP = 140, spGeo = new THREE.BufferGeometry(), spPos = new Float32Array(SP * 3);
  for (let i = 0; i < SP; i++) { const a = Math.random() * 6.28, r = 1 + Math.random() * 3.6; spPos[i * 3] = Math.cos(a) * r; spPos[i * 3 + 1] = Math.random() * 4 - 0.4; spPos[i * 3 + 2] = Math.sin(a) * r; }
  spGeo.setAttribute("position", new THREE.BufferAttribute(spPos, 3));
  const sparkles = new THREE.Points(spGeo, new THREE.PointsMaterial({ map: glowTex, color: 0xfff1b8, size: 0.09, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  world.add(sparkles);

  // ---------- sizing, pointer tilt, visibility ----------
  function size() {
    const w = box.clientWidth, h = box.clientHeight || 1;
    renderer.setSize(w, h, false); camera.aspect = w / h;
    const far = w / h < 0.9 ? 10.2 : 8.3;
    camera.position.set(0, 2.6, far); camera.lookAt(LOOK); camera.updateProjectionMatrix();
  }
  size(); window.addEventListener("resize", size);
  let tx = 0, ty = 0, cx = 0, cy = 0;
  box.addEventListener("pointermove", (e) => {
    const r = box.getBoundingClientRect();
    tx = ((e.clientX - r.left) / r.width - 0.5) * 0.6; ty = ((e.clientY - r.top) / r.height - 0.5) * 0.25;
  });
  box.addEventListener("pointerleave", () => { tx = ty = 0; });
  let visible = true;
  if ("IntersectionObserver" in window) new IntersectionObserver((es) => { visible = es[0].isIntersecting; }).observe(box);

  // ---------- animation ----------
  const clock = new THREE.Clock(); let t = 0, lastZap = 0, flipT = 0, pageIx = 0;
  function frame() {
    requestAnimationFrame(frame);
    if (!visible || document.hidden) return;
    const dt = Math.min(clock.getDelta(), 0.05); t += reduce ? dt * 0.25 : dt;
    cx += (tx - cx) * 0.05; cy += (ty - cy) * 0.05;
    world.rotation.y = Math.sin(t * 0.18) * 0.35 + cx; world.rotation.x = cy * 0.4;

    // page turning: a 4-second cycle (turn, then rest)
    flipT += dt / 4;
    if (flipT >= 1) {
      flipT = 0; pageIx++;
      leftTop.material.map = pagesL[(pageIx) % 2]; leftTop.material.needsUpdate = true;
      rightTop.material.map = pagesR[(pageIx + 1) % 2]; rightTop.material.needsUpdate = true;
      flipFront.material.map = pagesR[pageIx % 2]; flipFront.material.needsUpdate = true;
      flipBack.material.map = pagesL[(pageIx + 1) % 2]; flipBack.material.needsUpdate = true;
    }
    const k = Math.min(1, flipT / 0.55), ease = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
    hinge.rotation.z = ease * Math.PI * 0.97 + 0.12 * (1 - ease) * 0;
    hinge.position.y = 0.05 + Math.sin(ease * Math.PI) * 0.12;

    // bulb breathing like an idea switching on
    const pulse = 0.75 + 0.25 * Math.sin(t * 2.2) + (Math.random() < 0.02 ? 0.25 : 0);
    bulb.position.y = 2.25 + Math.sin(t * 1.2) * 0.08; bulb.rotation.y = Math.sin(t * 0.6) * 0.3;
    halo.material.opacity = 0.55 + 0.35 * pulse; halo.scale.setScalar(3.2 + pulse * 0.8);
    core.material.opacity = 0.7 + 0.3 * pulse; bulbLight.intensity = 1.8 + pulse * 1.4; bulbLight.position.y = bulb.position.y;
    filMat.color.setHSL(0.12, 1, 0.6 + 0.2 * pulse);

    // arcs flicker
    if (t - lastZap > 0.07) { lastZap = t; arcs.forEach((l, i) => (Math.random() < 0.7 ? zap(l, i) : (l.material.opacity *= 0.4))); }

    // subject ring turns; current pulses travel orb → bulb
    ring.rotation.y = t * 0.16;
    const bp = new THREE.Vector3(0, bulb.position.y - 0.3, 0), op = new THREE.Vector3();
    orbs.forEach((o) => {
      o.g.getWorldPosition(op); world.worldToLocal(op);
      const s = (t * 0.45 + o.phase) % 1;
      o.pulse.position.lerpVectors(op, bp, s); o.pulse.position.y += Math.sin(s * Math.PI) * 0.5;
      o.pulse.material.opacity = Math.sin(s * Math.PI) * 0.95;
      o.g.children[0].scale.setScalar(1 + 0.18 * Math.sin(t * 3 + o.phase * 12));
    });
    // formulas rise and fade
    floats.forEach((s) => {
      const u = s.userData; u.y += u.v * dt; if (u.y > 3.6) u.y = -0.2;
      const a = u.a + t * 0.08;
      s.position.set(Math.cos(a) * u.r, u.y, Math.sin(a) * u.r);
      s.material.opacity = Math.sin(Math.min(1, Math.max(0, (u.y + 0.2) / 3.8)) * Math.PI) * 0.9;
    });
    sparkles.rotation.y = -t * 0.05;
    renderer.render(scene, camera);
  }
  box.classList.add("ready");
  frame();
})();
