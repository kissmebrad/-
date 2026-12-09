// 서흥유화 메인 상단 3D 장면 (three.js)
// 다이캐스팅 샷 구간: 금형이 열리면 이형제를 뿌리고, 닫힌 뒤 플런저가 쇳물을 밀어 넣고,
// 돌아오면서 팁에 플런저 오일이 묻는 한 주기를 천천히 반복한다.
// 저사양·절전·모션 줄이기 설정·WebGL 없음이면 아무것도 하지 않고 기존 정지 그림(SVG)을 그대로 둔다.
// 주소에 ?3d=off 를 붙이면 강제로 끄고, ?3d=on 이면 사양 검사 없이 켠다.

(function () {
  const me = document.currentScript;
  const fig = document.querySelector('.heroart');
  if (!fig) return;
  const q = new URLSearchParams(location.search).get('3d');
  if (q === 'off') return;

  function capable() {
    if (q === 'on') return true;
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return false;
    const c = navigator.connection;
    if (c && (c.saveData || /(^|-)2g|3g/.test(c.effectiveType || ''))) return false;
    if (navigator.hardwareConcurrency && navigator.hardwareConcurrency < 4) return false;
    if (navigator.deviceMemory && navigator.deviceMemory < 4) return false;
    try {
      const t = document.createElement('canvas');
      if (!(t.getContext('webgl2') || t.getContext('webgl'))) return false;
    } catch (e) { return false; }
    return true;
  }
  if (!capable()) return;

  const base = new URL('.', me.src);
  const start = () => import(new URL('vendor/three-0.160.0.module.min.js', base).href).then(run).catch(() => {});
  const idle = () => (window.requestIdleCallback ? requestIdleCallback(start, { timeout: 2500 }) : setTimeout(start, 600));
  if (document.readyState === 'complete') idle(); else addEventListener('load', idle, { once: true });

  function run(THREE) {
    const svg = fig.querySelector('svg');
    const labels = svg ? [...svg.querySelectorAll('.s-txt')].map(t => t.textContent) : ['', ''];

    const box = document.createElement('div');
    box.className = 'h3d';
    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden', 'true');
    box.appendChild(canvas);
    const tags = labels.map((txt, i) => {
      const d = document.createElement('span');
      d.className = 'h3d-tag t' + (i + 1);
      d.innerHTML = '<b>' + (i + 1) + '</b>' + txt.replace(/[<&]/g, '');
      box.appendChild(d);
      return d;
    });

    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' });
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, innerWidth < 720 ? 1.25 : 1.5));
    renderer.outputColorSpace = THREE.SRGBColorSpace;

    const scene = new THREE.Scene();
    const cam = new THREE.PerspectiveCamera(32, 1.6, 0.1, 100);
    cam.position.set(3.2, 4.4, 13.5);
    const look = new THREE.Vector3(0, 0.7, 0);
    cam.lookAt(look);

    scene.add(new THREE.HemisphereLight(0xdfe9ff, 0x2a1a0a, 1.6));
    const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(5, 8, 6); scene.add(key);
    const rim = new THREE.DirectionalLight(0xf59e42, 1.4); rim.position.set(-6, 2, -4); scene.add(rim);
    const glow = new THREE.PointLight(0xff7a1a, 0, 6, 2); scene.add(glow);

    const steel = new THREE.MeshStandardMaterial({ color: 0x8fa6c6, metalness: 0.6, roughness: 0.35 });
    const steelD = new THREE.MeshStandardMaterial({ color: 0x6c84a6, metalness: 0.6, roughness: 0.4 });
    const sleeveM = new THREE.MeshStandardMaterial({ color: 0x8ea6c4, metalness: 0.85, roughness: 0.3, transparent: true, opacity: 0.35, side: THREE.DoubleSide, depthWrite: false });
    const tipM = new THREE.MeshStandardMaterial({ color: 0xc9894f, metalness: 0.9, roughness: 0.28 });
    const rodM = new THREE.MeshStandardMaterial({ color: 0xaab6c6, metalness: 0.9, roughness: 0.25 });
    const metalM = new THREE.MeshStandardMaterial({ color: 0xff7a1a, emissive: 0xff5a00, emissiveIntensity: 1.4, roughness: 0.6 });

    const rig = new THREE.Group(); rig.position.x = -2.1; scene.add(rig);

    // 금형 두 쪽 (왼쪽 고정, 오른쪽이 움직임). 맞닿는 면에 제품 모양 홈.
    const dieGeo = new THREE.BoxGeometry(1.4, 3.0, 2.6);
    const fixedDie = new THREE.Mesh(dieGeo, steelD); fixedDie.position.set(-0.7, 1.2, 0); rig.add(fixedDie);
    const moveDie = new THREE.Group(); rig.add(moveDie);
    const md = new THREE.Mesh(dieGeo, steel); md.position.set(0.7, 1.2, 0); moveDie.add(md);
    const cav = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.4, 1.5), new THREE.MeshStandardMaterial({ color: 0x0d1828, roughness: 0.9 }));
    cav.position.set(-0.03, 1.5, 0); rig.add(cav);
    const fill = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.4, 1.5), metalM); fill.position.set(-0.03, 1.5, 0); fill.scale.y = 0.001; rig.add(fill);
    // 다이베이스 판
    const plate = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.12, 3.2), new THREE.MeshStandardMaterial({ color: 0x1a2a40, metalness: 0.4, roughness: 0.7 }));
    plate.position.set(1.2, -0.42, 0); rig.add(plate);

    // 샷 슬리브 (금형 아래쪽으로 들어가는 관), 반투명으로 안이 보이게
    const SL = 4.2, sx0 = 0.0;
    const sleeve = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, SL, 40, 1, true), sleeveM);
    sleeve.rotation.z = Math.PI / 2; sleeve.position.set(sx0 + SL / 2, 0.15, 0); rig.add(sleeve);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.43, 0.05, 10, 40), rodM); ring.rotation.y = Math.PI / 2; ring.position.set(sx0 + SL, 0.15, 0); rig.add(ring);
    // 슬리브 안 쇳물
    const melt = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 1, 28), metalM);
    melt.rotation.z = Math.PI / 2; rig.add(melt);
    // 플런저 팁과 로드
    const tip = new THREE.Group(); rig.add(tip);
    const tipHead = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.42, 36), tipM); tipHead.rotation.z = Math.PI / 2; tip.add(tipHead);
    const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 3.4, 20), rodM); rod.rotation.z = Math.PI / 2; rod.position.x = 1.9; tip.add(rod);

    // 이형제 분무 노즐과 입자
    const nozzle = new THREE.Group(); rig.add(nozzle);
    const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 2.0, 12), rodM); arm.position.y = 1.0; nozzle.add(arm);
    const head = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.18, 0.3, 16), tipM); head.position.y = -0.05; nozzle.add(head);
    nozzle.position.set(0.0, 3.6, 0);

    function sprite(color) {
      const c = document.createElement('canvas'); c.width = c.height = 64;
      const g = c.getContext('2d'); const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      r.addColorStop(0, color); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64);
      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
    }
    const N = 260;
    const sprayPos = new Float32Array(N * 3), sprayVel = new Float32Array(N * 3), sprayLife = new Float32Array(N);
    const sprayGeo = new THREE.BufferGeometry(); sprayGeo.setAttribute('position', new THREE.BufferAttribute(sprayPos, 3));
    const sprayMat = new THREE.PointsMaterial({ size: 0.24, map: sprite('rgba(220,238,255,1)'), transparent: true, opacity: 0.95, depthWrite: false, blending: THREE.AdditiveBlending });
    const spray = new THREE.Points(sprayGeo, sprayMat); spray.frustumCulled = false; rig.add(spray);
    for (let i = 0; i < N; i++) { sprayLife[i] = -1; sprayPos[i * 3 + 1] = -99; }

    const D = 40;
    const dropPos = new Float32Array(D * 3), dropLife = new Float32Array(D);
    const dropGeo = new THREE.BufferGeometry(); dropGeo.setAttribute('position', new THREE.BufferAttribute(dropPos, 3));
    const drops = new THREE.Points(dropGeo, new THREE.PointsMaterial({ size: 0.14, map: sprite('rgba(255,190,90,1)'), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    drops.frustumCulled = false; rig.add(drops);
    for (let i = 0; i < D; i++) { dropLife[i] = -1; dropPos[i * 3 + 1] = -99; }

    // 한 주기(초): 0~1.6 금형 열림+분무, 1.6~2.4 닫힘, 2.4~3.6 사출, 3.6~5.2 충전 유지, 5.2~7.0 팁 복귀+오일
    const CYCLE = 7.6;
    const ease = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
    const TIP_BACK = SL - 0.55, TIP_FWD = 0.55;
    let si = 0, di = 0;

    function emitSpray(n) {
      for (let k = 0; k < n; k++) {
        const i = si++ % N, a = Math.random() * Math.PI * 2, s = 0.6 + Math.random() * 0.9;
        sprayPos[i * 3] = nozzle.position.x; sprayPos[i * 3 + 1] = nozzle.position.y - 0.2; sprayPos[i * 3 + 2] = (Math.random() - 0.5) * 0.2;
        sprayVel[i * 3] = Math.cos(a) * 1.6 * s; sprayVel[i * 3 + 1] = -2.6 * s; sprayVel[i * 3 + 2] = Math.sin(a) * 1.1 * s;
        sprayLife[i] = 1.1;
      }
    }
    function emitDrop(x) {
      const i = di++ % D;
      dropPos[i * 3] = x + (Math.random() - 0.5) * 0.3; dropPos[i * 3 + 1] = 0.75 + Math.random() * 0.2; dropPos[i * 3 + 2] = (Math.random() - 0.5) * 0.5;
      dropLife[i] = 0.9;
    }

    let px = 0, py = 0, tx = 0, ty = 0;
    addEventListener('pointermove', e => { tx = e.clientX / innerWidth - 0.5; ty = e.clientY / innerHeight - 0.5; }, { passive: true });

    function resize() {
      const w = fig.clientWidth || 560, h = Math.round(w / 1.6);
      box.style.height = h + 'px';
      renderer.setSize(w, h, false);
      cam.aspect = w / h; cam.updateProjectionMatrix();
    }

    const v = new THREE.Vector3();
    const anchors = [new THREE.Vector3(), new THREE.Vector3()];
    function placeTags() {
      anchors[0].copy(fixedDie.position).add(v.set(-0.9, 1.7, 1.3)); anchors[1].copy(tip.position).add(v.set(0.9, -0.75, 0.4));
      const w = box.clientWidth, h = box.clientHeight;
      anchors.forEach((a, i) => {
        v.copy(a); rig.localToWorld(v); v.project(cam);
        const x = Math.max(10, Math.min((v.x + 1) / 2 * w, w - tags[i].offsetWidth + 6));
        tags[i].style.transform = `translate(${x.toFixed(1)}px,${((1 - v.y) / 2 * h).toFixed(1)}px)`;
      });
    }

    let last = performance.now(), t0 = last, running = true, shown = false, slow = 0;
    function frame(now) {
      if (!running) return;
      const dt = Math.min(0.05, (now - last) / 1000); last = now;
      if (dt > 0.045) slow++; else if (slow > 0) slow -= 0.25;
      if (slow > 90) { stop(true); return; } // 계속 버벅이면 정지 그림으로 되돌림
      const t = ((now - t0) / 1000) % CYCLE;

      const open = t < 1.6 ? 1 - ease((t - 0.0) / 0.3) * 0 : 1 - ease((t - 1.6) / 0.8);
      const opening = t > 6.6 ? ease((t - 6.6) / 1.0) : 0;
      const gap = Math.max(open * (t < 2.4 ? 1 : 0), opening);
      moveDie.position.x = gap * 1.7;
      nozzle.position.y = 3.6 - (t < 1.6 ? ease(t / 0.4) * 1.5 - ease((t - 1.2) / 0.4) * 1.5 : 0) ;
      nozzle.position.x = gap * 0.85;
      if (t > 0.4 && t < 1.3) emitSpray(6);

      let tipX;
      if (t < 2.4) tipX = TIP_BACK;
      else if (t < 3.6) tipX = TIP_BACK - (TIP_BACK - TIP_FWD) * ease((t - 2.4) / 1.2);
      else if (t < 5.2) tipX = TIP_FWD;
      else tipX = TIP_FWD + (TIP_BACK - TIP_FWD) * ease((t - 5.2) / 1.6);
      tip.position.set(sx0 + tipX, 0.15, 0);
      if (t > 5.3 && t < 6.8 && Math.random() < 0.35) emitDrop(sx0 + tipX - 0.1);

      const shot = t < 2.4 ? 0 : t < 3.6 ? ease((t - 2.4) / 1.2) : t < 6.6 ? 1 : 0;
      const mLen = Math.max(0.001, (tipX - 0.2) - sx0 - 0.1);
      const showMelt = t > 0.2 && t < 3.6;
      melt.visible = showMelt && mLen > 0.05;
      melt.scale.y = Math.max(0.001, Math.min(2.2, mLen) * (1 - shot * 0.98));
      melt.position.set(sx0 + tipX - 0.21 - melt.scale.y / 2, 0.15, 0);
      fill.scale.y = Math.max(0.001, shot);
      fill.position.y = 0.8 + 0.7 * shot;
      metalM.emissiveIntensity = 1.2 + Math.sin(now / 180) * 0.15;
      glow.intensity = shot > 0 && t < 6.6 ? 3.5 * (t < 5.2 ? 1 : 1 - (t - 5.2) / 1.4) : (melt.visible ? 1.5 : 0);
      glow.position.set(t < 3.6 ? tipX - 0.8 : 0, t < 3.6 ? 0.4 : 1.5, 0.8);

      for (let i = 0; i < N; i++) {
        if (sprayLife[i] <= 0) continue;
        sprayLife[i] -= dt;
        sprayVel[i * 3 + 1] -= 3 * dt;
        sprayPos[i * 3] += sprayVel[i * 3] * dt; sprayPos[i * 3 + 1] += sprayVel[i * 3 + 1] * dt; sprayPos[i * 3 + 2] += sprayVel[i * 3 + 2] * dt;
        if (sprayLife[i] <= 0 || sprayPos[i * 3 + 1] < 0.3) { sprayLife[i] = 0; sprayPos[i * 3 + 1] = -99; }
      }
      sprayGeo.attributes.position.needsUpdate = true;
      for (let i = 0; i < D; i++) {
        if (dropLife[i] <= 0) continue;
        dropLife[i] -= dt; dropPos[i * 3 + 1] -= 0.5 * dt;
        if (dropLife[i] <= 0) dropPos[i * 3 + 1] = -99;
      }
      dropGeo.attributes.position.needsUpdate = true;

      px += (tx - px) * 0.04; py += (ty - py) * 0.04;
      rig.rotation.y = -0.32 + px * 0.5 + Math.sin(now / 5000) * 0.06;
      rig.rotation.x = py * 0.12;
      renderer.render(scene, cam);
      placeTags();
      if (!shown) { shown = true; fig.classList.add('is3d'); resize(); }
      raf = requestAnimationFrame(frame);
    }

    let raf = 0;
    function go() { if (!running) { running = true; last = performance.now(); raf = requestAnimationFrame(frame); } }
    function pause() { running = false; cancelAnimationFrame(raf); }
    function stop(fallback) {
      pause();
      if (fallback) { fig.classList.remove('is3d'); box.remove(); renderer.dispose(); }
    }

    fig.appendChild(box);
    resize();
    addEventListener('resize', resize, { passive: true });
    const io = new IntersectionObserver(es => es.forEach(e => (e.isIntersecting && !document.hidden ? go() : pause())));
    io.observe(box);
    document.addEventListener('visibilitychange', () => (document.hidden ? pause() : go()));
    canvas.addEventListener('webglcontextlost', () => stop(true));
    running = false; go();
  }
})();
