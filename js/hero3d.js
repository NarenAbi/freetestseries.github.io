// 3D hero: a three-phase stator (R, Y, B coils) producing a rotating magnetic field,
// a spinning rotor, the field vector, travelling 3-phase sine waves and sparks.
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
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  } catch (e) {
    return fallback();
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 100);
  camera.position.set(0, 0.4, 9.5);

  scene.add(new THREE.AmbientLight(0x8899ff, 0.55));
  const key = new THREE.PointLight(0x19d3b7, 1.4, 30); key.position.set(4, 4, 6); scene.add(key);
  const rim = new THREE.PointLight(0xff7a59, 0.9, 30); rim.position.set(-5, -3, 4); scene.add(rim);
  const top = new THREE.DirectionalLight(0xffffff, 0.6); top.position.set(0, 5, 5); scene.add(top);

  const motor = new THREE.Group();
  motor.rotation.x = -0.45;
  scene.add(motor);

  // Stator ring
  const steel = new THREE.MeshStandardMaterial({ color: 0x2b3870, metalness: 0.75, roughness: 0.3 });
  const stator = new THREE.Mesh(new THREE.TorusGeometry(2.35, 0.22, 32, 160), steel);
  motor.add(stator);
  const statorInner = new THREE.Mesh(new THREE.TorusGeometry(2.0, 0.05, 16, 160),
    new THREE.MeshStandardMaterial({ color: 0x19d3b7, emissive: 0x0a5f55, metalness: 0.4, roughness: 0.4 }));
  motor.add(statorInner);

  // Six coils: R at 0°/180°, Y at 120°/300°, B at 240°/60°
  const PHASES = [
    { color: 0xef4b4b, shift: 0 },
    { color: 0xf5c518, shift: (2 * Math.PI) / 3 },
    { color: 0x3b82f6, shift: (4 * Math.PI) / 3 }
  ];
  const coils = [];
  const coilGeo = new THREE.TorusGeometry(0.34, 0.11, 16, 48);
  [[0, 0], [1, 2], [2, 4], [0, 3], [1, 5], [2, 1]].forEach(([p, slot]) => {
    const ang = slot * (Math.PI / 3);
    const mat = new THREE.MeshStandardMaterial({
      color: PHASES[p].color, emissive: PHASES[p].color, emissiveIntensity: 0.2, metalness: 0.5, roughness: 0.35
    });
    const m = new THREE.Mesh(coilGeo, mat);
    m.position.set(Math.cos(ang) * 1.72, Math.sin(ang) * 1.72, 0);
    m.rotation.order = "ZYX"; // coil axis points radially
    m.rotation.set(0, Math.PI / 2, ang);
    motor.add(m);
    coils.push({ mesh: m, phase: PHASES[p] });
  });

  // Rotor: cylinder with bars
  const rotor = new THREE.Group();
  const rotorBody = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.05, 0.9, 48),
    new THREE.MeshStandardMaterial({ color: 0x1b2457, metalness: 0.35, roughness: 0.55 }));
  rotorBody.rotation.x = Math.PI / 2;
  rotor.add(rotorBody);
  const barMat = new THREE.MeshStandardMaterial({ color: 0xd9a441, metalness: 0.9, roughness: 0.25 });
  for (let i = 0; i < 16; i++) {
    const a = (i / 16) * Math.PI * 2;
    const bar = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.09, 1.0), barMat);
    bar.position.set(Math.cos(a) * 1.0, Math.sin(a) * 1.0, 0);
    rotor.add(bar);
  }
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 2.2, 24),
    new THREE.MeshStandardMaterial({ color: 0xcfd6e6, metalness: 0.95, roughness: 0.2 }));
  shaft.rotation.x = Math.PI / 2;
  rotor.add(shaft);
  motor.add(rotor);

  // Field vector (arrow) in the rotor plane
  const arrow = new THREE.Group();
  const glow = new THREE.MeshBasicMaterial({ color: 0x19d3b7 });
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.3, 12), glow);
  stem.position.y = 0.65;
  const head = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.38, 20), glow);
  head.position.y = 1.45;
  arrow.add(stem, head);
  arrow.position.z = 0.62;
  motor.add(arrow);

  // Travelling three-phase waves behind the motor
  const N = 220, waves = [];
  PHASES.forEach((ph, i) => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: ph.color, transparent: true, opacity: 0.85 }));
    line.position.set(0, -2.75 - i * 0.02, -1.5);
    scene.add(line);
    waves.push({ geo, ph });
  });

  // Sparks
  const P = 420, pos = new Float32Array(P * 3);
  for (let i = 0; i < P; i++) {
    const r = 3 + Math.random() * 3.5, a = Math.random() * Math.PI * 2, z = (Math.random() - 0.5) * 4;
    pos[i * 3] = Math.cos(a) * r; pos[i * 3 + 1] = Math.sin(a) * r * 0.75; pos[i * 3 + 2] = z - 1;
  }
  const pgeo = new THREE.BufferGeometry();
  pgeo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const sparks = new THREE.Points(pgeo, new THREE.PointsMaterial({ color: 0x9fefff, size: 0.045, transparent: true, opacity: 0.8 }));
  scene.add(sparks);

  // Interaction
  let mx = 0, my = 0;
  window.addEventListener("pointermove", (e) => {
    mx = e.clientX / innerWidth - 0.5;
    my = e.clientY / innerHeight - 0.5;
  }, { passive: true });

  function resize() {
    const w = box.clientWidth, h = box.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.position.z = w < 520 ? 11 : 9.5;
    camera.updateProjectionMatrix();
  }
  const ro = new ResizeObserver(resize);
  ro.observe(box);
  resize();

  let visible = true;
  const io = new IntersectionObserver((en) => { visible = en[0].isIntersecting; if (visible) loop(); });
  io.observe(box);

  const omega = 1.6;
  let running = false;
  function draw(t) {
    const th = omega * t;
    coils.forEach(({ mesh, phase }) => {
      const v = Math.sin(th - phase.shift);
      mesh.material.emissiveIntensity = 0.15 + 0.85 * Math.abs(v);
      const s = 1 + 0.08 * Math.abs(v);
      mesh.scale.set(s, s, s);
    });
    arrow.rotation.z = -th;               // field rotates at synchronous speed
    rotor.rotation.z = -th * 0.96;        // rotor slips slightly behind
    waves.forEach(({ geo, ph }) => {
      const a = geo.attributes.position.array;
      for (let i = 0; i < N; i++) {
        const x = (i / (N - 1)) * 12 - 6;
        a[i * 3] = x;
        a[i * 3 + 1] = 0.45 * Math.sin(x * 1.3 - th - ph.shift);
        a[i * 3 + 2] = 0;
      }
      geo.attributes.position.needsUpdate = true;
    });
    sparks.rotation.z = t * 0.05;
    motor.rotation.y += ((mx * 0.6) - motor.rotation.y) * 0.05;
    motor.rotation.x += ((-0.45 + my * 0.4) - motor.rotation.x) * 0.05;
    motor.position.y = 0.35 + Math.sin(t * 0.9) * 0.08;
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
