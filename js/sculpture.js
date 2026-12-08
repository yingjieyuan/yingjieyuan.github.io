/* 3D "team dynamics" sculpture. Default: Stack, blocks that come apart and rebuild the tower together.
   Other variants (network, rings, flock) can be chosen with data-s on #sculpture.
   Uses three.js (js/vendor/three.min.js). Renders into #sculpture; does nothing if WebGL is unavailable. */
{
const host = document.getElementById('sculpture');
if (host && window.THREE) {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); } catch (e) { renderer = null; }
  if (renderer) {
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    renderer.outputEncoding = THREE.sRGBEncoding;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    host.appendChild(renderer.domElement);
    const scene = new THREE.Scene();
    const cam = new THREE.PerspectiveCamera(32, 1, 0.1, 100);
    cam.position.set(0, 0, 11);

    /* studio environment for glossy reflections */
    const pm = new THREE.PMREMGenerator(renderer);
    const env = new THREE.Scene();
    const box = new THREE.Mesh(new THREE.BoxGeometry(20, 20, 20), new THREE.MeshBasicMaterial({ color: 0x222222, side: THREE.BackSide }));
    env.add(box);
    const panel = (w, h, x, y, z, ry, c) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c || 0xffffff, side: THREE.DoubleSide })); m.position.set(x, y, z); m.rotation.y = ry; env.add(m); };
    panel(8, 3, 0, 7, 0, 0); env.children[env.children.length - 1].rotation.x = Math.PI / 2;
    panel(3, 10, -9, 0, 0, Math.PI / 2); panel(3, 10, 9, 0, 2, -Math.PI / 2); panel(10, 2, 0, -2, -9, 0, 0x888888);
    scene.environment = pm.fromScene(env, 0.04).texture;
    scene.add(new THREE.HemisphereLight(0xffffff, 0x444444, 0.4));
    const key = new THREE.DirectionalLight(0xffffff, 1.2); key.position.set(4, 6, 6); scene.add(key);

    const black = new THREE.MeshPhysicalMaterial({ color: 0x0b0b0b, roughness: 0.22, metalness: 0.15, clearcoat: 1, clearcoatRoughness: 0.08 });
    const acid = new THREE.MeshStandardMaterial({ color: 0xe4ff1a, emissive: 0xc8e000, emissiveIntensity: 0.55, roughness: 0.3 });
    const up = new THREE.Vector3(0, 1, 0), tmp = new THREE.Vector3();
    let tx = 0, ty = 0, rx = 0, ry = 0;
    addEventListener('pointermove', e => { tx = (e.clientY / innerHeight - .5) * .5; ty = (e.clientX / innerWidth - .5) * .9; }, { passive: true });
    const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
    const clamp = x => Math.max(0, Math.min(1, x));

    /* each variant builds into a group and returns an update(k) function */
    const V = {
      /* 1 · network: members joined by ties; yellow pulses carry information */
      network(g) {
        const base = [[0, 0.2, 0, .62], [-1.9, 1.5, .4, .42], [1.7, 1.8, -.6, .48], [2.2, -0.6, .7, .38], [-2.1, -1.1, -.5, .5], [0.4, -2.2, .3, .4], [-0.6, 2.7, -1.1, .3], [0.9, 0.7, 1.7, .34]];
        const ties = [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [1, 6], [2, 6], [2, 3], [4, 5], [1, 4], [0, 7], [3, 5]];
        const nodes = base.map(([x, y, z, r], i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 32), black); m.userData = { b: new THREE.Vector3(x, y, z), ph: i * 1.7 }; g.add(m); return m; });
        const cyl = new THREE.CylinderGeometry(0.075, 0.075, 1, 20, 1, true);
        const links = ties.map(([a, b]) => { const m = new THREE.Mesh(cyl, black); g.add(m); return { m, a: nodes[a], b: nodes[b] }; });
        const pulses = Array.from({ length: 4 }, (_, i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.11, 20, 14), acid); g.add(m); return { m, l: links[(i * 3) % links.length], t: i / 4, s: 0.004 + i * 0.0012 }; });
        return k => {
          for (const n of nodes) { const d = n.userData; n.position.set(d.b.x + Math.sin(k * .7 + d.ph) * .22, d.b.y + Math.cos(k * .6 + d.ph) * .22, d.b.z + Math.sin(k * .5 + d.ph * 2) * .22); }
          for (const l of links) { tmp.subVectors(l.b.position, l.a.position); const len = tmp.length(); l.m.position.copy(l.a.position).addScaledVector(tmp, .5); l.m.scale.set(1, len, 1); l.m.quaternion.setFromUnitVectors(up, tmp.normalize()); }
          for (const p of pulses) { p.t += p.s; if (p.t > 1) { p.t = 0; p.l = links[Math.floor(Math.random() * links.length)]; } p.m.position.lerpVectors(p.l.a.position, p.l.b.position, p.t); }
          g.rotation.y = k * .18;
        };
      },
      /* 2 · rings: interlocked rings; none holds without the others (interdependence) */
      rings(g) {
        const tg = new THREE.TorusGeometry(1.55, 0.2, 40, 140);
        const spec = [[0, 0, 0, 0, 0, black], [1.5, .2, 0, Math.PI / 2, .3, black], [-1.5, -.2, 0, Math.PI / 2, -.3, black], [0, 1.45, .1, .2, Math.PI / 2, acid], [0, -1.45, -.1, -.2, Math.PI / 2, black]];
        const rs = spec.map(([x, y, z, a, b, mat], i) => { const m = new THREE.Mesh(tg, mat); m.position.set(x, y, z); m.rotation.set(a, b, 0); m.userData = { a, b, ph: i * 1.3 }; g.add(m); return m; });
        g.scale.setScalar(.72);
        return k => {
          rs.forEach(m => { const d = m.userData; m.rotation.x = d.a + Math.sin(k * .5 + d.ph) * .12; m.rotation.y = d.b + Math.cos(k * .4 + d.ph) * .12; });
          g.rotation.y = k * .15; g.rotation.z = Math.sin(k * .2) * .1;
        };
      },
      /* 3 · flock: individuals that form three subgroups, then merge into one team, then split again */
      flock(g) {
        const N = 54, geo = new THREE.SphereGeometry(0.17, 24, 16);
        const sub = [new THREE.Vector3(-2, 1.3, 0), new THREE.Vector3(2, 1, -.4), new THREE.Vector3(0, -1.9, .4)];
        const ms = Array.from({ length: N }, (_, i) => {
          const m = new THREE.Mesh(geo, i % 18 === 0 ? acid : black);
          const r = () => (Math.random() - .5);
          const a = sub[i % 3].clone().add(new THREE.Vector3(r() * 1.6, r() * 1.6, r() * 1.6));
          const u = new THREE.Vector3().setFromSphericalCoords(1.9 + r() * .3, Math.acos(1 - 2 * (i + .5) / N), i * 2.39996);
          m.userData = { a, u, ph: i * .9, sc: .75 + Math.random() * .6 }; m.scale.setScalar(m.userData.sc); g.add(m); return m;
        });
        return k => {
          const c = (k * .12) % 1, w = ease(clamp(c < .5 ? (c - .15) / .25 : 1 - (c - .65) / .25));
          for (const m of ms) { const d = m.userData; m.position.lerpVectors(d.a, d.u, w); m.position.x += Math.sin(k * .9 + d.ph) * .08; m.position.y += Math.cos(k * .8 + d.ph) * .08; }
          g.rotation.y = k * .2;
        };
      },
      /* 4 · stack: blocks that come apart and build the tower back together */
      stack(g) {
        const bg = new THREE.BoxGeometry(1, 1, 1); const matte = black.clone(); matte.envMapIntensity = .35; matte.roughness = .35; g.scale.setScalar(.85);
        const lay = [[0, -2.1, 0, 2.6, .7, 1.1], [-.25, -1.25, .1, 2, .7, 1.1], [.35, -.4, -.1, 1.7, .7, 1.1], [-.1, .45, 0, 2.2, .7, 1.1], [.25, 1.3, .1, 1.4, .7, 1.1], [-.15, 2.15, 0, 1, .7, 1.1]];
        const bs = lay.map(([x, y, z, sx, sy, sz], i) => {
          const m = new THREE.Mesh(bg, i === 3 ? acid : matte); m.scale.set(sx, sy, sz);
          const ang = i * 1.05; m.userData = { h: new THREE.Vector3(x, y, z), o: new THREE.Vector3(x + Math.cos(ang) * 1.6, y * 1.25, z + Math.sin(ang) * 1.6), ph: i * .8, rz: (i % 2 ? 1 : -1) * .35 };
          g.add(m); return m;
        });
        return k => {
          const c = (k * .1) % 1;
          bs.forEach((m, i) => {
            const d = m.userData, t = ease(clamp(c < .5 ? (c - .1 - i * .03) / .2 : 1 - (c - .6 - (5 - i) * .03) / .2));
            m.position.lerpVectors(d.h, d.o, t); m.rotation.set(0, t * d.rz * 2 + Math.sin(k * .4 + d.ph) * .05, t * d.rz);
          });
          g.rotation.y = k * .22 + .4;
        };
      }
      ,
      /* 5 · build: a modernist building that assembles itself piece by piece, then comes apart and starts again */
      build(g) {
        const bg = new THREE.BoxGeometry(1, 1, 1);
        const matte = black.clone(); matte.envMapIntensity = .35; matte.roughness = .35;
        const glass = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .05, metalness: 0, transmission: .0, transparent: true, opacity: .18, clearcoat: 1 });
        const parts = []; let order = 0;
        const add = (mat, x, y, z, sx, sy, sz, from) => { const m = new THREE.Mesh(bg, mat); m.scale.set(sx, sy, sz); const h = new THREE.Vector3(x, y, z); m.userData = { h, o: h.clone().add(from), i: order++ }; g.add(m); parts.push(m); return m; };
        const rnd = i => new THREE.Vector3(Math.cos(i * 2.3) * 3, 2.5 + (i % 3), Math.sin(i * 2.3) * 3);
        const W = 2.4, D = 1.6, H = .8, floors = 5, y0 = -2.2;
        add(matte, 0, y0 - .12, 0, W + .5, .14, D + .5, new THREE.Vector3(0, -2, 0)); /* plinth */
        for (let f = 0; f < floors; f++) {
          const y = y0 + f * H, sh = f === 3 ? .9 : 0; /* fourth floor cantilevers out */
          for (const [cx, cz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) add(matte, cx * (W / 2 - .08), y + H / 2, cz * (D / 2 - .08), .1, H - .1, .1, rnd(order));
          add(glass, sh / 2, y + H / 2, 0, W - .2 + sh, H - .14, D - .2, rnd(order));
          add(f === 3 ? acid : matte, sh / 2, y + H, 0, W + .12 + sh, .1, D + .12, rnd(order));
        }
        add(matte, -.5, y0 + floors * H + .25, -.2, .8, .4, .7, new THREE.Vector3(0, 3, 0)); /* roof box */
        const N = parts.length; g.scale.setScalar(.9); g.position.y = -.1;
        return k => {
          const c = (k * .055) % 1; /* 0-.55 build, .55-.8 hold, .8-1 lift away */
          for (const m of parts) {
            const d = m.userData, s = d.i / N;
            const t = c < .8 ? 1 - ease(clamp((c - s * .5) / .06)) : ease(clamp((c - .8 - (1 - s) * .12) / .06));
            m.position.lerpVectors(d.h, d.o, t);
            m.rotation.set(t * .6, t * (d.i % 2 ? .8 : -.8), 0);
            m.visible = t < .995;
          }
          g.rotation.y = k * .16 + .5;
        };
      }
      ,
      /* 6 · shelf: books slide in one by one to fill a bookshelf, then are drawn out again */
      shelf(g) {
        const bg = new THREE.BoxGeometry(1, 1, 1);
        const matte = black.clone(); matte.envMapIntensity = .35; matte.roughness = .35;
        const paper = new THREE.MeshStandardMaterial({ color: 0xf2f2ee, roughness: .8 });
        const grey = new THREE.MeshPhysicalMaterial({ color: 0x8f8f8f, roughness: .45, clearcoat: .5 });
        const W = 3.4, D = 1.1, rows = 4, RH = 1.15, T = .08, y0 = -2.3;
        const frame = (x, y, z, sx, sy, sz) => { const m = new THREE.Mesh(bg, matte); m.position.set(x, y, z); m.scale.set(sx, sy, sz); g.add(m); };
        frame(-W / 2, y0 + rows * RH / 2, 0, T, rows * RH + T, D); frame(W / 2, y0 + rows * RH / 2, 0, T, rows * RH + T, D);
        for (let r = 0; r <= rows; r++) frame(0, y0 + r * RH, 0, W + T, T, D);
        const books = []; let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
        const mats = [paper, grey, paper, black, grey, paper];
        for (let r = 0; r < rows; r++) {
          let x = -W / 2 + T / 2 + .04; const lim = W / 2 - T / 2 - .05 - (r === 1 ? .6 : 0) - (r === 3 ? .35 : 0);
          while (true) {
            const w = .12 + rnd() * .14, h = RH * (.6 + rnd() * .3), d = D * (.7 + rnd() * .2);
            if (x + w > lim) break;
            const mat = (r === 2 && books.filter(b => b.userData.r === 2).length === 5) ? acid : mats[Math.floor(rnd() * mats.length)];
            const m = new THREE.Mesh(bg, mat); m.scale.set(w, h, d);
            const h0 = new THREE.Vector3(x + w / 2, y0 + r * RH + T / 2 + h / 2, -D / 2 + .05 + d / 2);
            m.userData = { h: h0, r, i: books.length }; g.add(m); books.push(m); x += w + .01;
          }
        }
        const N = books.length; g.scale.setScalar(.82); g.position.y = -.05;
        return k => {
          const c = (k * .05) % 1; /* 0-.5 fill, .5-.68 hold, .68-1 draw out */
          for (const m of books) {
            const d = m.userData, s = d.i / N;
            let t;
            if (c < .68) t = 1 - ease(clamp((c - s * .42) / .06));
            else { const s2 = ((d.i * 7) % N) / N; t = ease(clamp((c - .68 - s2 * .26) / .05)); }
            m.position.copy(d.h); m.position.z += t * 2.6; m.position.y += t * .5;
            m.rotation.set(-t * .5, 0, 0);
            m.visible = t < .98;
          }
          g.rotation.y = -.45 + Math.sin(k * .25) * .25;
        };
      }
    };
    const pick = () => V[host.dataset.s] ? host.dataset.s : 'stack';
    let group, update;
    const build = v => { if (group) { scene.remove(group); } group = new THREE.Group(); scene.add(group); update = V[v](group); host.dataset.s = v; };
    build(pick());
    addEventListener('sculptchange', e => { build(e.detail); if (RM) frame(performance.now()); });

    let frame;
    const size = () => { const r = host.getBoundingClientRect(); if (!r.width) return; renderer.setSize(r.width, r.height, false); cam.aspect = r.width / r.height; cam.position.z = r.width / r.height < .8 ? 14 : 11; cam.updateProjectionMatrix(); if (RM && typeof frame === 'function') frame(performance.now()); };
    frame = t => {
      const k = t * 0.001;
      update(k);
      rx += (tx - rx) * .04; ry += (ty - ry) * .04;
      group.rotation.x = rx; group.rotation.y += ry;
      renderer.render(scene, cam);
      group.rotation.y -= ry;
      if (!RM) requestAnimationFrame(frame);
    };
    const ro = new ResizeObserver(size); ro.observe(host); size();
    requestAnimationFrame(frame);
    host.classList.add('on');
  }
}
}
