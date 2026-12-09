// 메인 상단 3D 장면 (실리콘 사슬 + 거품이 떠올라 꺼지는 장면)
// 데스크탑·충분한 사양에서만 실행. 그 밖에는 기존 사진 배경 그대로 둠.
(function () {
  const hero = document.querySelector('.hero.h3d');
  if (!hero) return;
  const mq = (q) => window.matchMedia && window.matchMedia(q).matches;
  const conn = navigator.connection || {};
  const weak = mq('(max-width: 900px)') || mq('(prefers-reduced-motion: reduce)') || conn.saveData ||
    (navigator.hardwareConcurrency && navigator.hardwareConcurrency < 4) ||
    (navigator.deviceMemory && navigator.deviceMemory < 4);
  if (weak) return;
  try { const t = document.createElement('canvas'); if (!t.getContext('webgl2')) return; } catch (e) { return; }

  const start = () => import(new URL(hero.dataset.three, document.baseURI).href).then((THREE) => run(THREE)).catch(() => {});
  if ('requestIdleCallback' in window) requestIdleCallback(start, { timeout: 1500 }); else setTimeout(start, 600);

  function run(THREE) {
    const canvas = document.createElement('canvas');
    canvas.className = 'h3dcanvas';
    canvas.setAttribute('aria-hidden', 'true');
    hero.prepend(canvas);
    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'low-power' });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
    camera.position.set(0, 0, 18);

    scene.add(new THREE.AmbientLight(0xffffff, 0.55));
    const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(5, 6, 8); scene.add(key);
    const rim = new THREE.DirectionalLight(0x8fd3d4, 1.2); rim.position.set(-6, -2, -4); scene.add(rim);

    // 실리콘(PDMS) 사슬: Si(청록)–O(주황) 골격 + 메틸기(회색)
    const chain = new THREE.Group();
    const sph = new THREE.SphereGeometry(1, 24, 16);
    const mSi = new THREE.MeshStandardMaterial({ color: 0x2bb3b1, roughness: 0.35, metalness: 0.2 });
    const mO = new THREE.MeshStandardMaterial({ color: 0xf08a4b, roughness: 0.4 });
    const mC = new THREE.MeshStandardMaterial({ color: 0xc9d3dd, roughness: 0.6 });
    const mB = new THREE.MeshStandardMaterial({ color: 0x9fb3c4, roughness: 0.7 });
    const bond = new THREE.CylinderGeometry(0.12, 0.12, 1, 10);
    const up = new THREE.Vector3(0, 1, 0);
    function link(a, b) {
      const d = new THREE.Vector3().subVectors(b, a);
      const m = new THREE.Mesh(bond, mB);
      m.scale.set(1, d.length(), 1);
      m.position.copy(a).addScaledVector(d, 0.5);
      m.quaternion.setFromUnitVectors(up, d.normalize());
      chain.add(m);
    }
    const N = 14, pts = [];
    for (let i = 0; i < N; i++) {
      const t = i / (N - 1), ang = t * Math.PI * 3.2;
      pts.push(new THREE.Vector3(Math.cos(ang) * 1.6, (t - 0.5) * 11, Math.sin(ang) * 1.6));
    }
    pts.forEach((p, i) => {
      const si = i % 2 === 0;
      const a = new THREE.Mesh(sph, si ? mSi : mO);
      a.scale.setScalar(si ? 0.55 : 0.4);
      a.position.copy(p); chain.add(a);
      if (i) link(pts[i - 1], p);
      if (si) {
        const out = new THREE.Vector3(p.x, 0, p.z).normalize();
        [-1, 1].forEach((s) => {
          const q = p.clone().addScaledVector(out, 1.25).add(new THREE.Vector3(0, s * 0.55, 0));
          const c = new THREE.Mesh(sph, mC); c.scale.setScalar(0.32); c.position.copy(q); chain.add(c); link(p, q);
        });
      }
    });
    chain.rotation.z = -0.35; chain.scale.setScalar(0.78);
    scene.add(chain);

    // 거품: 아래에서 떠올라 위쪽에서 꺼짐
    const B = 70;
    const bubbleMat = new THREE.MeshStandardMaterial({ color: 0xdff4f5, transparent: true, opacity: 0.22, roughness: 0.05, metalness: 0.1, depthWrite: false });
    const bubbles = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 20, 14), bubbleMat, B);
    const st = [];
    const rnd = (a, b) => a + Math.random() * (b - a);
    function reset(b, first) {
      b.x = rnd(-3.5, 3.5); b.z = rnd(-4, 2); b.y = first ? rnd(-7, 6) : rnd(-9, -7);
      b.r = rnd(0.12, 0.45); b.v = rnd(0.6, 1.4); b.pop = rnd(2.5, 6.5); b.p = 0; b.ph = Math.random() * 6.28;
    }
    for (let i = 0; i < B; i++) { st.push({}); reset(st[i], true); }
    scene.add(bubbles);
    const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), P = new THREE.Vector3();

    function size() {
      const w = hero.clientWidth, h = hero.clientHeight;
      renderer.setSize(w, h, false);
      camera.aspect = w / h; camera.updateProjectionMatrix();
      // 글 영역(왼쪽)을 피해 오른쪽에 배치
      const halfW = Math.tan((camera.fov * Math.PI) / 360) * camera.position.z * camera.aspect;
      chain.position.x = halfW * 0.6; bubbles.position.x = halfW * 0.6;
    }
    size();
    window.addEventListener('resize', size);

    let mx = 0, my = 0;
    hero.addEventListener('pointermove', (e) => {
      const r = hero.getBoundingClientRect();
      mx = (e.clientX - r.left) / r.width - 0.5; my = (e.clientY - r.top) / r.height - 0.5;
    });

    let visible = true, last = performance.now(), raf = 0;
    new IntersectionObserver((en) => { visible = en[0].isIntersecting; if (visible) loop(); }).observe(hero);
    document.addEventListener('visibilitychange', () => { if (!document.hidden) loop(); });

    function frame(now) {
      const dt = Math.min((now - last) / 1000, 0.05); last = now;
      chain.rotation.y += dt * 0.25;
      chain.rotation.x += ((my * 0.3) - chain.rotation.x) * 0.03;
      camera.position.x += ((mx * 1.5) - camera.position.x) * 0.03;
      camera.lookAt(0, 0, 0);
      for (let i = 0; i < B; i++) {
        const b = st[i];
        b.y += b.v * dt; b.ph += dt * 2;
        let s = b.r;
        if (b.y > b.pop) { b.p += dt * 4; s = b.r * (1 + b.p * 0.6) * Math.max(0, 1 - b.p); if (b.p >= 1) reset(b, false); }
        P.set(b.x + Math.sin(b.ph) * 0.15, b.y, b.z); S.setScalar(Math.max(s, 0.0001));
        bubbles.setMatrixAt(i, M.compose(P, Q, S));
      }
      bubbles.instanceMatrix.needsUpdate = true;
      renderer.render(scene, camera);
    }
    function loop() {
      cancelAnimationFrame(raf);
      const tick = (now) => { if (!visible || document.hidden) return; frame(now); raf = requestAnimationFrame(tick); };
      last = performance.now(); raf = requestAnimationFrame(tick);
    }
    hero.classList.add('h3d-on');
    loop();
  }
})();
