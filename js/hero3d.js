// 3D hero: "the electric world" — a floating island where electricity is generated (wind turbine, solar panels),
// transmitted (tower and lines) and used (a city with glowing windows, a running motor and a big LED bulb).
// Glowing energy pulses travel along the wires, an RGB LED ring chases around the island and three-phase
// waves (R, Y, B) circle it.
(function () {
  const box = document.getElementById("hero-visual");
  const canvas = document.getElementById("hero-canvas");
  if (!box || !canvas) return;

  function fallback() {
    box.classList.add("no-webgl");
    box.insertAdjacentHTML("afterbegin", `
      <div class="css3d"><div class="ring r1"></div><div class="ring r2"></div><div class="ring r3"></div><div class="core"></div></div>`);
  }
  if (!window.THREE) return fallback();

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: (window.devicePixelRatio || 1) < 2, alpha: true, powerPreference: "low-power" });
  } catch (e) {
    return fallback();
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); visible = false; }, false);

  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 100);
  const LOOK = new THREE.Vector3(0, 0.75, 0);

  // ---------- helpers ----------
  function canvasTex(w, h, paint) {
    const c = document.createElement("canvas"); c.width = w; c.height = h;
    paint(c.getContext("2d"), w, h);
    const t = new THREE.CanvasTexture(c);
    t.anisotropy = 4;
    return t;
  }
  const glowTex = canvasTex(128, 128, (g, w) => {
    const r = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
    r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(0.25, "rgba(255,255,255,.55)");
    r.addColorStop(0.6, "rgba(255,255,255,.12)"); r.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = r; g.fillRect(0, 0, w, w);
  });
  function glow(color, size, opacity) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({
      map: glowTex, color, transparent: true, opacity: opacity == null ? 1 : opacity,
      blending: THREE.AdditiveBlending, depthWrite: false
    }));
    s.scale.set(size, size, 1);
    return s;
  }
  const std = (o) => new THREE.MeshStandardMaterial(o);

  // ---------- lights ----------
  scene.add(new THREE.AmbientLight(0x8090ff, 0.5));
  const bulbLight = new THREE.PointLight(0xffd27a, 2.2, 14, 1.6); bulbLight.position.set(0, 2.0, 0); scene.add(bulbLight);
  const cyan = new THREE.PointLight(0x19d3b7, 1.0, 30); cyan.position.set(5, 4, 6); scene.add(cyan);
  const coral = new THREE.PointLight(0xff7a59, 0.8, 30); coral.position.set(-6, 2, 4); scene.add(coral);
  const sun = new THREE.DirectionalLight(0xffffff, 0.45); sun.position.set(-2, 6, 4); scene.add(sun);

  const world = new THREE.Group();
  scene.add(world);

  // ---------- island with glowing circuit traces ----------
  const traceTex = canvasTex(512, 512, (g, w) => {
    g.fillStyle = "#0d1540"; g.fillRect(0, 0, w, w);
    g.lineCap = "round"; g.lineJoin = "round";
    const cols = ["#19d3b7", "#3b82f6", "#a78bfa", "#19d3b7", "#22d3ee"];
    for (let i = 0; i < 46; i++) {
      g.strokeStyle = cols[i % cols.length]; g.globalAlpha = 0.5 + Math.random() * 0.5; g.lineWidth = 2 + Math.random() * 2;
      let x = Math.random() * w, y = Math.random() * w;
      g.beginPath(); g.moveTo(x, y);
      for (let k = 0; k < 4; k++) {
        if (k % 2) x += (Math.random() - 0.5) * 220; else y += (Math.random() - 0.5) * 220;
        g.lineTo(x, y);
      }
      g.stroke();
      g.fillStyle = g.strokeStyle; g.beginPath(); g.arc(x, y, 4.5, 0, Math.PI * 2); g.fill();
    }
    g.globalAlpha = 1;
  });
  const islandTop = new THREE.Mesh(new THREE.CircleGeometry(3.1, 72),
    std({ color: 0x1a2560, emissive: 0xffffff, emissiveMap: traceTex, emissiveIntensity: 0.55, map: traceTex, metalness: 0.4, roughness: 0.55 }));
  islandTop.rotation.x = -Math.PI / 2; islandTop.position.y = 0.001;
  world.add(islandTop);
  const islandBody = new THREE.Mesh(new THREE.CylinderGeometry(3.1, 2.3, 0.55, 72, 1, true),
    std({ color: 0x18215a, metalness: 0.7, roughness: 0.35, side: THREE.DoubleSide }));
  islandBody.position.y = -0.275;
  world.add(islandBody);
  const islandBottom = new THREE.Mesh(new THREE.CircleGeometry(2.3, 64), std({ color: 0x0f1640, metalness: 0.6, roughness: 0.5 }));
  islandBottom.rotation.x = Math.PI / 2; islandBottom.position.y = -0.55;
  world.add(islandBottom);
  const underGlow = glow(0x19d3b7, 6, 0.35); underGlow.position.y = -0.9; world.add(underGlow);

  // RGB LED ring around the rim
  const LEDS = 64, leds = [];
  const ledGeo = new THREE.SphereGeometry(0.065, 10, 8);
  for (let i = 0; i < LEDS; i++) {
    const a = (i / LEDS) * Math.PI * 2;
    const m = new THREE.Mesh(ledGeo, new THREE.MeshBasicMaterial({ color: 0xffffff }));
    m.position.set(Math.cos(a) * 3.12, -0.08, Math.sin(a) * 3.12);
    world.add(m);
    leds.push(m);
  }

  // ---------- the big LED bulb in the centre ----------
  const bulb = new THREE.Group();
  const metal = std({ color: 0xc9d1e6, metalness: 0.95, roughness: 0.22 });
  const screw = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.55, 32), metal);
  screw.position.y = 0.33;
  bulb.add(screw);
  for (let i = 0; i < 4; i++) {
    const ridge = new THREE.Mesh(new THREE.TorusGeometry(0.37, 0.035, 8, 32), metal);
    ridge.rotation.x = Math.PI / 2; ridge.position.y = 0.14 + i * 0.13;
    bulb.add(ridge);
  }
  const tip = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 12), std({ color: 0x2b2f3a, metalness: 0.6, roughness: 0.4 }));
  tip.position.y = 0.06; bulb.add(tip);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.38, 0.4, 32), std({ color: 0xf4f6ff, metalness: 0.2, roughness: 0.35 }));
  neck.position.y = 0.8; bulb.add(neck);
  const glass = new THREE.Mesh(new THREE.SphereGeometry(0.95, 48, 32),
    std({ color: 0xfff4d6, emissive: 0xffd27a, emissiveIntensity: 0.25, transparent: true, opacity: 0.3, roughness: 0.05, metalness: 0.1, depthWrite: false }));
  glass.position.y = 1.85; glass.scale.set(1, 1.08, 1);
  bulb.add(glass);
  // LED filaments: glowing strips standing in a circle
  const filMat = new THREE.MeshBasicMaterial({ color: 0xffd36b });
  const filaments = [];
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2;
    const f = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.9, 8), filMat);
    f.position.set(Math.cos(a) * 0.3, 1.8, Math.sin(a) * 0.3);
    f.rotation.z = Math.cos(a) * 0.18; f.rotation.x = -Math.sin(a) * 0.18;
    bulb.add(f); filaments.push(f);
  }
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.12, 0.6, 12), std({ color: 0xe8ecff, metalness: 0.3, roughness: 0.3 }));
  stem.position.y = 1.2; bulb.add(stem);
  const bulbGlow = glow(0xffcf6b, 4.2, 0.9); bulbGlow.position.y = 1.85; bulb.add(bulbGlow);
  const bulbCore = glow(0xffffff, 1.6, 0.9); bulbCore.position.y = 1.85; bulb.add(bulbCore);
  world.add(bulb);

  // ---------- wind turbine ----------
  const turbine = new THREE.Group();
  const white = std({ color: 0xf1f4ff, metalness: 0.25, roughness: 0.4 });
  const tower = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.1, 2.5, 16), white);
  tower.position.y = 1.25; turbine.add(tower);
  const nacelle = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.16, 0.42), white);
  nacelle.position.set(0, 2.52, 0); turbine.add(nacelle);
  const rotor = new THREE.Group(); rotor.position.set(0, 2.52, 0.24); turbine.add(rotor);
  rotor.add(new THREE.Mesh(new THREE.SphereGeometry(0.08, 16, 12), white));
  for (let i = 0; i < 3; i++) {
    const blade = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.05, 0.02), white);
    blade.position.y = 0.55;
    const arm = new THREE.Group(); arm.rotation.z = (i / 3) * Math.PI * 2; arm.add(blade);
    rotor.add(arm);
  }
  turbine.position.set(-1.85, 0, -1.25);
  turbine.rotation.y = 0.35;
  world.add(turbine);

  // ---------- solar panels ----------
  const solarTex = canvasTex(256, 160, (g, w, h) => {
    g.fillStyle = "#0b2a7a"; g.fillRect(0, 0, w, h);
    g.strokeStyle = "#7fb2ff"; g.lineWidth = 3;
    for (let x = 0; x <= w; x += w / 6) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
    for (let y = 0; y <= h; y += h / 4) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    const sh = g.createLinearGradient(0, 0, w, h); sh.addColorStop(0, "rgba(255,255,255,.35)"); sh.addColorStop(0.5, "rgba(255,255,255,0)");
    g.fillStyle = sh; g.fillRect(0, 0, w, h);
  });
  const solar = new THREE.Group();
  const panelMat = std({ map: solarTex, emissive: 0x3b6cff, emissiveMap: solarTex, emissiveIntensity: 0.45, metalness: 0.6, roughness: 0.25 });
  [[-0.38, 0], [0.38, 0]].forEach(([x]) => {
    const p = new THREE.Mesh(new THREE.BoxGeometry(0.68, 0.03, 0.46), [white, white, panelMat, white, white, white]);
    p.position.set(x, 0.42, 0); p.rotation.x = -0.5;
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.4, 8), white);
    leg.position.set(x, 0.2, 0.05);
    solar.add(p, leg);
  });
  solar.position.set(-2.05, 0, 0.85); solar.rotation.y = 0.6;
  world.add(solar);

  // ---------- transmission tower ----------
  const tw = [], H = 2.7;
  const L = (a, b) => tw.push(a[0], a[1], a[2], b[0], b[1], b[2]);
  const lv = [0, 0.9, 1.8, 2.4];
  const wAt = (y) => 0.32 * (1 - y / (H * 1.15));
  for (let i = 0; i < lv.length - 1; i++) {
    const y0 = lv[i], y1 = lv[i + 1], a = wAt(y0), b = wAt(y1);
    [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([sx, sz]) => L([sx * a, y0, sz * a], [sx * b, y1, sz * b]));
    [[[-1, -1], [1, -1]], [[1, -1], [1, 1]], [[1, 1], [-1, 1]], [[-1, 1], [-1, -1]]].forEach(([p, q]) => {
      L([p[0] * a, y0, p[1] * a], [q[0] * b, y1, q[1] * b]);
      L([q[0] * a, y0, q[1] * a], [p[0] * b, y1, p[1] * b]);
      L([p[0] * b, y1, p[1] * b], [q[0] * b, y1, q[1] * b]);
    });
  }
  const tp = wAt(2.4); L([-tp, 2.4, 0], [0, H, 0]); L([tp, 2.4, 0], [0, H, 0]);
  [1.8, 2.4].forEach((y, k) => { const arm = 0.55 - k * 0.1; L([-arm, y, 0], [arm, y, 0]); L([-arm, y, 0], [-wAt(y), y + 0.18, 0]); L([arm, y, 0], [wAt(y), y + 0.18, 0]); });
  const twGeo = new THREE.BufferGeometry(); twGeo.setAttribute("position", new THREE.Float32BufferAttribute(tw, 3));
  const pylon = new THREE.LineSegments(twGeo, new THREE.LineBasicMaterial({ color: 0xb9c6ff }));
  pylon.position.set(1.85, 0, -1.25); pylon.rotation.y = -0.5;
  world.add(pylon);

  // ---------- city with twinkling windows ----------
  const city = new THREE.Group(), buildings = [];
  const winCols = ["#ffd36b", "#9fefff", "#ffffff", "#ff9bd0", "#b9a4ff", "#7dffb2"];
  [[0, 0, 0.42, 1.25], [0.42, 0.12, 0.34, 0.8], [-0.36, 0.2, 0.3, 0.95], [0.15, 0.5, 0.32, 0.6], [-0.15, -0.38, 0.28, 0.7], [0.5, -0.3, 0.26, 1.05]]
    .forEach(([x, z, s, h], i) => {
      const tex = canvasTex(64, 128, (g, w, hh) => {
        g.fillStyle = "#141c4a"; g.fillRect(0, 0, w, hh);
        for (let yy = 8; yy < hh - 6; yy += 14) for (let xx = 6; xx < w - 6; xx += 14) {
          if (Math.random() < 0.72) { g.fillStyle = winCols[(Math.random() * winCols.length) | 0]; g.fillRect(xx, yy, 8, 8); }
        }
      });
      tex.repeat.set(1, h / 1.2);
      tex.wrapT = THREE.RepeatWrapping;
      const side = std({ color: 0x232d66, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: 0.9, map: tex, metalness: 0.3, roughness: 0.5 });
      const roof = std({ color: 0x2c3878, metalness: 0.5, roughness: 0.4 });
      const b = new THREE.Mesh(new THREE.BoxGeometry(s, h, s), [side, side, roof, roof, side, side]);
      b.position.set(x, h / 2, z);
      city.add(b);
      buildings.push({ mat: side, ph: i * 1.7 });
    });
  const beacon = glow(0xff4d6d, 0.35, 1); beacon.position.set(0, 1.35, 0); city.add(beacon);
  city.position.set(1.95, 0, 0.85);
  world.add(city);

  // ---------- running motor with a fan ----------
  const motor = new THREE.Group();
  const motorBody = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.6, 32), std({ color: 0x3b82f6, metalness: 0.7, roughness: 0.3 }));
  motorBody.rotation.z = Math.PI / 2; motorBody.position.y = 0.34; motor.add(motorBody);
  for (let i = 0; i < 7; i++) {
    const fin = new THREE.Mesh(new THREE.TorusGeometry(0.27, 0.018, 6, 28), std({ color: 0x9fb6ff, metalness: 0.8, roughness: 0.3 }));
    fin.rotation.y = Math.PI / 2; fin.position.set(-0.24 + i * 0.08, 0.34, 0); motor.add(fin);
  }
  const foot = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.08, 0.36), std({ color: 0x1b2457, metalness: 0.6, roughness: 0.4 }));
  foot.position.y = 0.04; motor.add(foot);
  const mshaft = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.25, 12), metal);
  mshaft.rotation.z = Math.PI / 2; mshaft.position.set(0.42, 0.34, 0); motor.add(mshaft);
  const fan = new THREE.Group(); fan.position.set(0.55, 0.34, 0); motor.add(fan);
  for (let i = 0; i < 4; i++) {
    const bl = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.22, 0.09), std({ color: 0x19d3b7, emissive: 0x19d3b7, emissiveIntensity: 0.4 }));
    bl.position.y = 0.12; const arm = new THREE.Group(); arm.rotation.x = (i / 4) * Math.PI * 2; arm.add(bl); fan.add(arm);
  }
  motor.position.set(-0.15, 0, 2.15); motor.rotation.y = -0.35;
  world.add(motor);

  // ---------- power lines with travelling energy pulses ----------
  const P = (x, y, z) => new THREE.Vector3(x, y, z);
  const routes = [
    { pts: [P(-1.85, 2.45, -1.25), P(0, 3.0, -1.6), P(1.85, 2.65, -1.25)], color: 0x22d3ee },   // turbine → tower
    { pts: [P(1.85, 2.4, -1.25), P(2.2, 1.9, -0.2), P(1.95, 1.3, 0.85)], color: 0x7dffb2 },     // tower → city
    { pts: [P(1.85, 1.8, -1.25), P(1.0, 2.6, -0.5), P(0.0, 2.8, 0.0)], color: 0xffd36b },       // tower → bulb
    { pts: [P(-2.05, 0.5, 0.85), P(-1.2, 0.9, 0.5), P(-0.3, 0.6, 0.15)], color: 0x6aa8ff },     // solar → bulb
    { pts: [P(0.3, 0.45, 0.2), P(0.4, 0.8, 1.2), P(0.25, 0.6, 2.15)], color: 0xa78bfa }         // bulb → motor
  ];
  const pulseSets = [];
  routes.forEach((r, k) => {
    const curve = new THREE.CatmullRomCurve3(r.pts);
    const wire = new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.012, 6, false),
      new THREE.MeshBasicMaterial({ color: r.color, transparent: true, opacity: 0.45 }));
    world.add(wire);
    const n = 5, pos = new Float32Array(n * 3);
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    const pts = new THREE.Points(g, new THREE.PointsMaterial({
      map: glowTex, color: r.color, size: 0.42, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending
    }));
    world.add(pts);
    pulseSets.push({ curve, g, n, off: k * 0.13 });
  });

  // ---------- three-phase waves circling the island ----------
  const PH = [0xef4b4b, 0xf5c518, 0x3b82f6], WN = 260, waves = [];
  PH.forEach((c, i) => {
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(WN * 3), 3));
    const line = new THREE.LineLoop(g, new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: 0.75 }));
    world.add(line);
    waves.push({ g, shift: (i * 2 * Math.PI) / 3 });
  });

  // ---------- colourful floating sparkles ----------
  const SP = 260, spos = new Float32Array(SP * 3), scol = new Float32Array(SP * 3);
  const palette = [0x19d3b7, 0xffd36b, 0x6aa8ff, 0xff7a59, 0xa78bfa, 0xffffff].map((c) => new THREE.Color(c));
  for (let i = 0; i < SP; i++) {
    const r = 2.5 + Math.random() * 3.8, a = Math.random() * Math.PI * 2;
    spos[i * 3] = Math.cos(a) * r; spos[i * 3 + 1] = -1 + Math.random() * 5; spos[i * 3 + 2] = Math.sin(a) * r;
    const c = palette[i % palette.length]; scol[i * 3] = c.r; scol[i * 3 + 1] = c.g; scol[i * 3 + 2] = c.b;
  }
  const sg = new THREE.BufferGeometry();
  sg.setAttribute("position", new THREE.BufferAttribute(spos, 3)); sg.setAttribute("color", new THREE.BufferAttribute(scol, 3));
  const sparkles = new THREE.Points(sg, new THREE.PointsMaterial({
    map: glowTex, size: 0.16, vertexColors: true, transparent: true, opacity: 0.9, depthWrite: false, blending: THREE.AdditiveBlending
  }));
  scene.add(sparkles);

  // ---------- interaction, sizing, animation ----------
  let mx = 0, my = 0;
  window.addEventListener("pointermove", (e) => {
    mx = e.clientX / innerWidth - 0.5;
    my = e.clientY / innerHeight - 0.5;
  }, { passive: true });

  let camR = 10.5;
  function resize() {
    const w = box.clientWidth, h = box.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camR = w < 520 ? 12.5 : 10.5;
    camera.updateProjectionMatrix();
  }
  const ro = new ResizeObserver(resize);
  ro.observe(box);
  resize();

  let visible = true;
  const io = new IntersectionObserver((en) => { visible = en[0].isIntersecting; if (visible) loop(); });
  io.observe(box);

  const col = new THREE.Color();
  let running = false, spin = 0, last = 0;
  function draw(t) {
    const dt = Math.min(0.05, Math.max(0, t - last)); last = t;
    spin += dt * 0.16;
    world.rotation.y = spin + mx * 0.5;
    world.position.y = Math.sin(t * 0.8) * 0.08;

    // camera orbits slightly with the pointer
    const el = 0.33 - my * 0.2;
    camera.position.set(0, LOOK.y + Math.sin(el) * camR, Math.cos(el) * camR);
    camera.lookAt(LOOK);

    // bulb breathes
    const pulse = 0.82 + 0.18 * Math.sin(t * 2.2);
    bulbGlow.material.opacity = 0.65 + 0.3 * pulse;
    bulbGlow.scale.setScalar(3.7 + 0.6 * pulse);
    bulbLight.intensity = 1.7 + 0.8 * pulse;
    glass.material.emissiveIntensity = 0.2 + 0.25 * pulse;

    rotor.rotation.z = -t * 2.4;          // turbine blades
    fan.rotation.x = t * 9;               // motor fan
    beacon.material.opacity = Math.sin(t * 4) > 0.2 ? 1 : 0.15;

    // RGB LED chase
    for (let i = 0; i < LEDS; i++) {
      col.setHSL(((i / LEDS) - t * 0.12) % 1 + 1, 0.95, 0.6);
      leds[i].material.color.copy(col);
    }
    // windows twinkle
    buildings.forEach((b) => { b.mat.emissiveIntensity = 0.65 + 0.35 * Math.sin(t * 1.3 + b.ph); });

    // energy pulses
    pulseSets.forEach((s) => {
      const a = s.g.attributes.position.array;
      for (let i = 0; i < s.n; i++) {
        const u = ((t * 0.32 + s.off + i / s.n) % 1);
        const p = s.curve.getPointAt(u);
        a[i * 3] = p.x; a[i * 3 + 1] = p.y; a[i * 3 + 2] = p.z;
      }
      s.g.attributes.position.needsUpdate = true;
    });

    // three-phase waves on a ring
    waves.forEach(({ g, shift }) => {
      const a = g.attributes.position.array;
      for (let i = 0; i < WN; i++) {
        const th = (i / WN) * Math.PI * 2;
        const r = 3.55;
        a[i * 3] = Math.cos(th) * r;
        a[i * 3 + 1] = -0.25 + 0.22 * Math.sin(th * 6 - t * 2.2 - shift);
        a[i * 3 + 2] = Math.sin(th) * r;
      }
      g.attributes.position.needsUpdate = true;
    });

    sparkles.rotation.y = -t * 0.04;
    sparkles.position.y = Math.sin(t * 0.5) * 0.1;
    renderer.render(scene, camera);
  }

  function loop() {
    if (running || reduce) return;
    running = true;
    const tick = (ms) => {
      if (!visible || document.hidden) { running = false; return; }
      draw(ms / 1000);
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
  document.addEventListener("visibilitychange", () => { if (!document.hidden) loop(); });

  draw(0.6);
  box.classList.add("ready");
  loop();
})();
