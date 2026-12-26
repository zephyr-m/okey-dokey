// Живой Okey-Dokey на странице: пишет имя, рисует раскраску и выкройку, повторяет палец. Сантиметры.
import * as T from './vendor/three.module.min.js';
import ABC from './strokes.js';
import DATA from './body-data.js';
const {PI, sin, cos, abs, min, max, hypot, atan2, sign} = Math, $ = q => document.querySelector(q);
const cv = $('#live3'), W = new T.Scene(), R = new T.WebGLRenderer({canvas: cv, antialias: true, powerPreference: 'high-performance'});
R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
const BG = '#ffc31c'; W.background = new T.Color(BG); R.toneMapping = T.NoToneMapping;
const cam = new T.PerspectiveCamera(24, 1, 1, 600);
/* свет съёмочного павильона: большой софтбокс сверху, узкие полосы по бокам */
{ const e = new T.Scene(); e.background = new T.Color('#3a3e43'); const L = (w, h, p, i, c = '#fff') => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({color: new T.Color(c).multiplyScalar(i), side: T.DoubleSide})); m.position.set(...p); m.lookAt(0, 0, 0); e.add(m); };
  L(11, 7, [-3, 11, 2], 5); L(1.6, 12, [12, 4, 4], 6); L(2.4, 10, [-12, 3, 1], 3.2, '#eef6ff'); L(12, 1.2, [0, 6, 13], 2.4); L(9, 4, [2, 5, -13], 3.4); L(40, 40, [0, -9, 0], .75);
  W.environment = new T.PMREMGenerator(R).fromScene(e, .025).texture; W.environmentIntensity = .62; }
const sun = new T.DirectionalLight('#fffaf2', 1.7); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 9; sun.shadow.bias = -.0004; sun.shadow.normalBias = .04; Object.assign(sun.shadow.camera, {left: -17, right: 17, top: 17, bottom: -17, near: 5, far: 120}); W.add(sun, sun.target);
const rimL = new T.DirectionalLight('#dfeaff', .9); W.add(rimL, rimL.target);
const mat = (c, r, m, o = {}) => new T.MeshPhysicalMaterial({color: c, roughness: r, metalness: m, ...o}), V = {vertexColors: true};
const CY = '#22cdea', glowM = (i = 1.5) => mat('#0c3a44', .4, 0, {emissive: CY, emissiveIntensity: i});
const M = {shell: mat('#efeeea', .27, 0, {...V, clearcoat: .35, clearcoatRoughness: .28}), spot: mat('#16181b', .2, 0, {...V, clearcoat: .8, clearcoatRoughness: .06}), visor: mat('#090a0c', .16, 0, {...V, clearcoat: 1, clearcoatRoughness: .06}), skirt: mat('#1b1d20', .6, .1, V), tyre: mat('#1d1f22', .82, 0, V), rim: mat('#3c4148', .36, .45, V), collar: mat('#111316', .2, 0, {...V, clearcoat: 1, clearcoatRoughness: .08}),
  eyes: glowM(1.25), ring: glowM(.7), hub: mat('#aab3bc', .25, .9), pen: mat('#eeeeec', .32, 0, {clearcoat: .4}), black: mat('#17191c', .4, .1), ink: mat('#17304a', .7, 0),
  board: mat('#1c7a5a', .55, .1), pcb: mat('#22577a', .5, .1), chip: mat('#1b1d20', .5, .1), motor: mat('#c9ced3', .3, .85), batt: mat('#3b82d0', .5, .1), cell: mat('#2f63c4', .35, .1), servo: mat('#2f7fe0', .4, .1), tin: mat('#cfd4d8', .3, .9)};
const add = (g, m, p, x = 0, y = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
/* детали из body-data: точки, нормали и мягкая тень в углублениях */
const raw = (s, A) => new A(Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer), GEO = {};
for (const [k, d] of Object.entries(DATA)) { const q = raw(d.p, Int16Array), n = raw(d.n, Int8Array), a = raw(d.a, Uint8Array), P = new Float32Array(q.length), N = new Float32Array(n.length), C = new Float32Array(q.length); for (let i = 0; i < q.length; i++) { P[i] = q[i] / 32767 * d.e + d.c[i % 3]; N[i] = n[i] / 127; C[i] = (a[i / 3 | 0] / 255) ** 1.15; }
  const b = GEO[k] = new T.BufferGeometry(); b.setAttribute('position', new T.BufferAttribute(P, 3)); b.setAttribute('normal', new T.BufferAttribute(N, 3)); b.setAttribute('color', new T.BufferAttribute(C, 3)); b.setIndex(new T.BufferAttribute(raw(d.i, Uint16Array), 1)); }
const flip = g => { const b = g.clone(), p = b.attributes.position, n = b.attributes.normal, i = b.index.array; for (let k = 0; k < p.count; k++) { p.setX(k, -p.getX(k)); n.setX(k, -n.getX(k)); } for (let k = 0; k < i.length; k += 3) { const t = i[k]; i[k] = i[k + 1]; i[k + 1] = t; } return b; };
/* павильон и лист A4: чернила — холст */
{ const f = add(new T.PlaneGeometry(600, 600), new T.ShadowMaterial({color: '#7a4a00', opacity: .3}), W, 0, -.04); f.rotation.x = -PI / 2; f.castShadow = false; }
const PW = 29.7, PH = 21, K = 64, ink = document.createElement('canvas'); ink.width = PW * K; ink.height = PH * K; const g = ink.getContext('2d'), tex = new T.CanvasTexture(ink); tex.colorSpace = T.SRGBColorSpace; tex.anisotropy = 8;
add(new T.BoxGeometry(PW, .03, PH), [0, 1, 2, 3, 4, 5].map(i => i == 2 ? new T.MeshStandardMaterial({map: tex, roughness: .95, envMapIntensity: .75}) : mat('#e4e4e1', .9, 0)), W, 0, -.017);
const sheet = () => { g.fillStyle = '#fbfaf7'; g.fillRect(0, 0, ink.width, ink.height); tex.needsUpdate = true; };
const px = p => [(p[0] + PW / 2) * K, (p[1] + PH / 2) * K];
const line = (a, b, c = '#17304a', w = .2) => { g.strokeStyle = c; g.lineWidth = w * K; g.lineCap = 'round'; g.beginPath(); g.moveTo(...px(a)); g.lineTo(...px(b)); g.stroke(); tex.needsUpdate = true; };
/* сборка */
const bot = new T.Group(); W.add(bot);
const PEN = [-3.78, 4.6], AXLE = -1.1, WHEEL = {r: 2.4, x: 5.12, y: 2.4};
const parts = [], part = (out, turn = [0, 0, 0], home = [0, 0, 0]) => { const o = new T.Group(); Object.assign(o, {home, out, turn}); o.position.set(...home); bot.add(o); parts.push(o); return o; };
const wheels = [], lids = [];
const low = part([0, -.4, 0]); add(GEO.skirt, M.skirt, low);
for (const s of [1, -1]) { const lid = part([s * 4.6, 7.8, -3], [0, 0, s * -.5]), f = s > 0 ? q => q : flip; add(f(s > 0 ? GEO.shell : GEO.shellL), M.shell, lid); add(f(s > 0 ? GEO.spots : GEO.spotsL), M.spot, lid); lids.push(lid); }
const mask = part([1.8, 0, 6]); add(GEO.visor, M.visor, mask); add(GEO.eyes, M.eyes, mask);
for (const s of [1, -1]) { const w = part([s * 4.5, 0, 0], [0, 0, 0], [s * WHEEL.x, WHEEL.y, AXLE]), f = s > 0 ? q => q : flip; add(f(GEO.tyre), M.tyre, w); add(f(GEO.rim), M.rim, w); add(f(GEO.ring), M.ring, w); wheels.push(w); }
{ const c = add(new T.SphereGeometry(.62, 32, 24), M.hub, low, 0, .62, 3.5); c.castShadow = true; add(new T.TorusGeometry(.62, .17, 14, 40), M.skirt, low, 0, .86, 3.5).rotation.x = PI / 2; }
const box = (n, x, y, z, a, b, c, m) => add(new T.BoxGeometry(a, b, c), m, n, x, y, z);
const inn = part([0, 1.6, 0]); // начинка в настоящих размерах, проверка — shapes/parts.json
for (const s of [-1, 1]) { add(new T.CylinderGeometry(1.4, 1.4, 1.9, 48), M.motor, inn, s * 2.95, 3, AXLE).rotation.z = PI / 2; add(new T.CylinderGeometry(.25, .25, 1, 20), M.tin, inn, s * 4.35, 2.4, AXLE).rotation.z = PI / 2; box(inn, s * 2.8, 4.35, AXLE, 1.5, .3, 1.5, M.batt); }
const board = (g, x, y, z, turn) => { const o = new T.Group(); o.position.set(x, y, z); o.rotation.y = turn; g.add(o); box(o, 0, 0, 0, 3.2, .16, 3.5, M.pcb); box(o, .2, .25, 0, .7, .35, 1.9, M.chip); box(o, -1, .4, 1, .8, .6, 1.2, M.pen); };
const esp = (g, y, z) => { box(g, 0, y, z, 5.5, .16, 2.8, M.board); box(g, 1.5, y + .22, z, 1.8, .3, 1.6, M.tin); box(g, -2.4, y + .18, z, .75, .28, .9, M.tin); };
box(inn, 0, 1.55, -1.3, 2.1, .5, 7.7, M.chip); add(new T.CylinderGeometry(.92, .92, 6.5, 40), M.cell, inn, 0, 2.4, -1.3).rotation.x = PI / 2; esp(inn, 4.1, 1.3); board(inn, 0, 4.1, -3, 0); board(inn, 0, 5.4, -1.2, 0); box(inn, -2.35, 2.4, 2.15, 1.2, 2.3, 1.2, M.servo);
const lathe = (pts, m, p) => add(new T.LatheGeometry(pts.map(a => new T.Vector2(...a)), 48), m, p);
const pen = part([0, 6, 0], [0, 0, 0], [PEN[0], 0, PEN[1]]); // обычный маркер без колпачка, 11 см
lathe([[0, 0], [.1, .02], [.15, .12], [.17, .6]], M.ink, pen); lathe([[.17, .5], [.3, .62], [.36, 1.3], [.42, 1.42], [.46, 1.9]], M.black, pen); lathe([[.46, 1.85], [.53, 1.95], [.55, 2.1], [.55, 9.9], [.53, 10.02]], M.pen, pen); lathe([[.5, 10], [.54, 10.04], [.55, 10.12], [.55, 11.1], [.5, 11.28], [.38, 11.34], [0, 11.34]], M.black, pen); lathe([[.551, 9.45], [.558, 9.46], [.558, 9.6], [.551, 9.61]], M.ring, pen);
add(GEO.clip, M.collar, pen, -PEN[0], 0, -PEN[1]);
/* имя на боку: надпись ложится на поверхность надкрылья */
{ const c = document.createElement('canvas'); c.width = 512; c.height = 96; const q = c.getContext('2d'), t = new T.CanvasTexture(c), H = 32, write = () => { q.clearRect(0, 0, 512, 96); q.font = '600 74px "Exo 2",system-ui,sans-serif'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillStyle = '#fff'; q.fillText('okey-dokey', 256, 46); t.needsUpdate = true; }; t.anisotropy = 8; write(); document.fonts?.load('600 74px "Exo 2"').then(write); M.name = new T.MeshBasicMaterial({map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, color: '#5b636b'});
  const ray = new T.Raycaster(), probe = new T.Mesh(GEO.shell, M.shell), lay = (z0, z1, y0, y1, m, H = 32, V = 8) => { const P = [], U = [], I = []; for (let j = 0; j <= V; j++) for (let i = 0; i <= H; i++) { const z = z0 + (z1 - z0) * i / H, y = y0 + (y1 - y0) * j / V; ray.set(new T.Vector3(9, y, z), new T.Vector3(-1, 0, 0)); const o = ray.intersectObject(probe)[0]?.point ?? new T.Vector3(3, y, z); P.push(o.x + .012, o.y + .004, o.z); U.push(i / H, j / V); }
    for (let j = 0; j < V; j++) for (let i = 0; i < H; i++) { const a = j * (H + 1) + i, b = a + H + 1; I.push(a, a + 1, b, a + 1, b + 1, b); } const G = new T.BufferGeometry(); G.setAttribute('position', new T.Float32BufferAttribute(P, 3)); G.setAttribute('uv', new T.Float32BufferAttribute(U, 2)); G.setIndex(I); lids[0].add(new T.Mesh(G, m)); };
  lay(-3.85, -5.9, 3.05, 3.43, M.name, 32, 3); const sign_ = new T.TextureLoader().load('./logo.png'); sign_.anisotropy = 8; M.sign = M.name.clone(); M.sign.map = sign_; lay(3.72, 2.58, 3.05, 5.05, M.sign); }
/* мягкая тень соприкосновения и отсвет глаз */
const blob = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const q = c.getContext('2d'), r = q.createRadialGradient(128, 128, 20, 128, 128, 126); r.addColorStop(0, 'rgba(20,24,30,.62)'); r.addColorStop(.55, 'rgba(20,24,30,.36)'); r.addColorStop(1, 'rgba(20,24,30,0)'); q.fillStyle = r; q.fillRect(0, 0, 256, 256); const m = new T.Mesh(new T.PlaneGeometry(16.5, 16.5), new T.MeshBasicMaterial({map: new T.CanvasTexture(c), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2})); m.rotation.x = -PI / 2; W.add(m); return m; })();

/* рисунки: линии по точкам в сантиметрах, лист 29,7 × 21 */
const loop = (n, f) => Array.from({length: n + 1}, (_, i) => f(i / n)), arc = (x, y, a, b, t0 = 0, t1 = 2 * PI, n = 60) => loop(n, t => [x + a * cos(t0 + (t1 - t0) * t), y + b * sin(t0 + (t1 - t0) * t)]);
const wide = w => [...w].reduce((a, c) => a + (c == ' ' ? .5 : (ABC[c]?.[0] ?? 0)), 0), dots = {Ё: 'Е', ё: 'е'};
const text = say => { let rows = [say]; if (say.length > 8 && say.includes(' ')) { const m = say.length / 2, k = [...say].map((c, i) => c == ' ' ? i : -9).sort((a, b) => abs(a - m) - abs(b - m))[0]; rows = [say.slice(0, k), say.slice(k + 1)]; }
  rows = rows.map(w => [...w].map(c => dots[c] ? c : c).join('')); const H = min(6.4 / (rows.length > 1 ? 1.35 : 1), 25 / max(...rows.map(w => wide([...w].map(c => dots[c] || c).join('')))));
  const out = rows.flatMap((w, j) => { let x = -wide([...w].map(c => dots[c] || c).join('')) * H / 2; const y = (j - (rows.length - 1) / 2) * H * 1.75 + H * .42; return [...w].flatMap(c => { const g = ABC[dots[c] || c], at = x; x += c == ' ' ? .5 * H : (g?.[0] ?? 0) * H; const l = (g?.[1] ?? []).map(q => q.map(p => [at + p[0] * H, y + p[1] * H])), up = c == 'Ё' ? -1.22 : -.98; return dots[c] ? l.concat([.3, .52].map(k => [[at + k * H, y + up * H], [at + k * H + .05, y + up * H + .05]])) : l; }); });
  const end = max(...out.flat().map(p => p[0])), start = min(...out.flat().map(p => p[0])), low = max(...out.flat().map(p => p[1])) + 1.1; return low < 9 ? out.concat([loop(50, t => [start + (end - start) * t, low + sin(t * PI) * .7 - t * .4])]) : out; };
const bez = (a, b, c, d, n = 30) => loop(n, t => [0, 1].map(i => (1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t ** 3 * d[i]));
const DRAW = {
  bug: () => [[...arc(-1.4, 4.2, 8.6, 9.6, PI, 2 * PI, 90), [-10, 4.2]], arc(8.2, 2, 3.3, 3.1, -2.15, 1.75, 50), [[-1.4, -5.4], [-1.4, 4.2]], arc(-5.2, .6, 1.5, 1.6), arc(1.9, -.8, 1.9, 1.8), arc(-3.4, -2.9, .8, .7), arc(4, 2.3, .9, .9), arc(-7.2, 2.7, .8, .8), arc(9.4, 1.4, .45, .6), bez([9.4, -.9], [10, -3], [11, -3.6], [12.6, -4]), bez([8, -1.1], [8, -3.4], [8.8, -4.8], [10, -5.6]), ...[-6.6, -1.4, 3.8].map(x => [[x, 4.2], [x - .7, 6.2], [x - 1.7, 6.5]])],
  shirt: () => { const k = .285, half = s => [...bez([0, 52.5], [5.5, 52.5], [9, 55.5], [9, 62]), ...bez([9, 62], [12, 61], [18, 59.5], [22, 57.5]), ...bez([22, 57.5], [19.5, 51], [20.5, 42], [26, 38.5]), ...bez([26, 38.5], [25, 28], [25, 10], [26, 0]), [0, 0]].map(([x, y]) => [s * x * k - 5, 8.8 - y * k]);
    return [[...half(-1).reverse(), ...half(1)], [[-5, 6.8], [-5, 1.5]], [[-5.4, 2.1], [-5, 1.5], [-4.6, 2.1]], [...bez([5, 1.6], [6.6, -1], [8, -2.6], [9.4, -2.6]), ...bez([9.4, -2.6], [10.8, -2.6], [12.2, -1], [13.8, 1.6]), [13, 6.6], [5.8, 6.6], [5, 1.6]], [[9.4, 5.6], [9.4, .8]], [[9, 1.4], [9.4, .8], [9.8, 1.4]]]; }};
const L = {x: PEN[0], z: PEN[1] - AXLE}, me = {x: -9, z: 7, yaw: -.4, up: 1, job: [], at: 0, pt: 0, roll: [0, 0]};
const go = (lines, bye = 1) => { me.job = lines.filter(l => l.length > 1).map(l => l.map(p => [max(-14.2, min(14.2, p[0])), max(-9.9, min(9.9, p[1]))])); me.at = me.pt = 0; if (bye) { const l = [[2, -23], [2, -23]]; l.far = 1; me.job.push(l); } me.face = bye; };
const rolled = (v, w, dt) => { me.roll[0] += (v - w * WHEEL.x) / WHEEL.r * dt; me.roll[1] += (v + w * WHEEL.x) / WHEEL.r * dt; };
/* маркер едет туда, куда надо, а колёса подбирают ход и поворот */
const moved = (ux, uz, dt) => { const s = sin(me.yaw), c = cos(me.yaw), side = ux * c - uz * s, w = side / L.z; me.x += ux * dt; me.z += uz * dt; me.yaw += w * dt; rolled(ux * s + uz * c + w * L.x, w, dt); };
const turned = (w, dt) => { const s = sin(me.yaw), c = cos(me.yaw), ox = L.x * c + L.z * s, oz = -L.x * s + L.z * c; me.yaw += w * dt; const S = sin(me.yaw), C = cos(me.yaw); me.x += L.x * C + L.z * S - ox; me.z += -L.x * S + L.z * C - oz; rolled(0, w, dt); };
function step(dt) { const l = me.job[me.at];
  if (!l) { me.up += (1 - me.up) * min(1, dt * 5); if (me.face) { const d = -.2 - me.yaw; turned(max(-3, min(3, atan2(sin(d), cos(d)) * 4)), dt); } return; }
  const pen = me.pt > 0 && !l.far, p = l[me.pt], dx = p[0] - me.x, dz = p[1] - me.z, d = hypot(dx, dz), want = pen ? 0 : 1; me.up += max(-dt * 7, min(dt * 7, want - me.up));
  if (d < .02) { if (++me.pt >= l.length) { me.at++; me.pt = 0; } return; } if (abs(me.up - want) > .02) return;
  const s = min(pen ? 17 : 26, d / dt), a = [me.x, me.z]; moved(dx / d * s, dz / d * s, dt); if (pen) line(a, [me.x, me.z], '#17150f', .3); }
let blink = 3; function pose() { const s = sin(me.yaw), c = cos(me.yaw); bot.position.set(me.x - PEN[0] * c - PEN[1] * s, 0, me.z + PEN[0] * s - PEN[1] * c); bot.rotation.y = me.yaw; blob.position.set(bot.position.x, .004, bot.position.z); wheels.forEach((o, i) => { o.rotation.x = me.roll[1 - i]; }); pen.position.y = me.up * .3; M.eyes.emissiveIntensity = blink < .14 ? .1 : 1.25;
  sun.position.set(bot.position.x - 17, 44, bot.position.z + 17); sun.target.position.copy(bot.position); rimL.position.set(bot.position.x + 20, 16, bot.position.z - 26); rimL.target.position.copy(bot.position); }
/* пальцем по листу */
let free = 0, trace = null; const hit = new T.Raycaster(), flat = new T.Plane(new T.Vector3(0, 1, 0), 0), v3 = new T.Vector3(), spot = e => { const r = cv.getBoundingClientRect(); hit.setFromCamera(new T.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), cam); return hit.ray.intersectPlane(flat, v3) && abs(v3.x) < PW / 2 && abs(v3.z) < PH / 2 ? [v3.x, v3.z] : null; };
cv.addEventListener('pointerdown', e => { const p = free && spot(e); if (!p) return; trace = [p]; cv.setPointerCapture(e.pointerId); });
cv.addEventListener('pointermove', e => { if (!trace) return; const p = spot(e), q = trace.at(-1); if (p && hypot(p[0] - q[0], p[1] - q[1]) > .35) { line(q, p, '#8fdcf0', .5); trace.push(p); } });
const done = () => { const l = trace; trace = null; if (l?.length > 1) { if (me.at >= me.job.length) go([l], 0); else me.job.push(l); } }; cv.addEventListener('pointerup', done); cv.addEventListener('pointercancel', done);
/* режимы */
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches, field = $('#name'), rush = () => { if (calm) for (let i = 0; i < 60000 && me.at < me.job.length; i++) step(.016); };
const mode = k => { free = k == 'free'; cv.style.touchAction = free ? 'none' : 'pan-y'; document.querySelectorAll('[data-m]').forEach(b => b.setAttribute('aria-pressed', b.dataset.m == k)); sheet(); if (free) { me.job = []; me.at = 0; $('#tell').textContent = 'Веди пальцем по листу, он повторит линию.'; return; }
  $('#tell').textContent = {name: 'Пишет настоящими движениями: так же поедет и робот на столе.', bug: 'Раскраска: остаётся взять карандаши.', shirt: 'Футболка в масштабе листа. На рулоне бумаги то же самое, только в натуральную величину.'}[k]; go(k == 'name' ? text((field.value.trim() || 'Привет!').slice(0, 22)) : DRAW[k]()); rush(); };
document.querySelectorAll('[data-m]').forEach(b => b.onclick = () => mode(b.dataset.m)); $('#write').onsubmit = e => { e.preventDefault(); field.blur(); mode('name'); };
const size = () => { const w = cv.clientWidth, h = cv.clientHeight, tall = w / h < 1.25; R.setPixelRatio(min(2, devicePixelRatio)); R.setSize(w, h, false); cam.aspect = w / h; const d = max(81, 34 / Math.tan(12 * PI / 180) / cam.aspect / 2 * 1.06); const z = tall ? -4 : -5; cam.position.set(0, d * .8, z + d * .6); cam.lookAt(0, 0, z); cam.updateProjectionMatrix(); };
addEventListener('resize', size); let seen = 1, old = 0; const watch = new IntersectionObserver(e => { seen = e[0].isIntersecting; }); watch.observe(cv);
function draw(t) { const dt = max(0, min(.05, (t - old) / 1000)); old = t; if (!seen) return; if ((blink -= dt) < 0) blink = 2.5 + Math.random() * 3.5; for (let i = 0; i < 6; i++) step(dt / 6); pose(); R.render(W, cam); }
M.shell.color.set('#f0ab12'); M.name.color.set('#3a2f14'); M.sign.color.set('#3a2f14'); size(); mode('name'); cv.classList.add('on'); window.__a = {me, step, draw, mode}; if (!window.__stop) R.setAnimationLoop(draw); else draw(16);
