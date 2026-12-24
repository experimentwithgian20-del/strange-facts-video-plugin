// Cartoon emu in the cast's style (600 x 1000 design card, feet at y = 975, ~1.7 m tall): shaggy feather body with
// painted crescent + thick-thin plum ink, long neck (feathered low, blue skin high), small head with a big round eye,
// flat beak, scaly legs with three toes. Side view runs/walks facing screen-right; front view stands facing the lens.
import { Pen, INK, blobPts, Blob, curve, limb, eyeBall, taper, ellPts, thickAngle, mul, mix, P2, rnd } from "../bridge/toon";

const FEATHER = "#55463b", FEATHER_LT = "#776250", NECK = "#8ea3c4", HEADF = "#3f342d", BEAK = "#3b3633", LEG = "#8a7f6e";
export type EmuExpr = "calm" | "smug" | "angry" | "shock" | "happy";
export type EmuOpts = { phase?: number; mode?: "run" | "walk" | "stand" | "peck"; expr?: EmuExpr; light?: number; seed?: number; blink?: number; look?: number; hat?: boolean };

const DEF_LIGHT = (-120 * Math.PI) / 180;

/** brow + lid for an emu eye; big eye = the cartoon read at a distance */
const emuEye = (p: Pen, x: number, y: number, u: number, expr: EmuExpr, look: number, blink: number, facing: number) => {
  if (expr === "happy") { p.arc(x, y + 3 * u, 9 * u, 7 * u, 200, 340, 4 * u); return; }
  const shock = expr === "shock";
  const lid = blink >= 1 ? 0.96 : Math.max(blink * 0.9, expr === "smug" ? 0.5 : expr === "angry" ? 0.32 : 0);
  eyeBall(p, x, y, u, look, HEADF, lid, shock ? 0.5 : 0.9, (shock ? 12 : 10) * u, (shock ? 13 : 11) * u);
  if (expr === "angry") taper(p, [x - 11 * u * facing, y - 16 * u], [x + 11 * u * facing, y - 9 * u], 6 * u, 3.5 * u);
  if (expr === "smug") taper(p, [x - 10 * u * facing, y - 16 * u], [x + 10 * u * facing, y - 19 * u], 5 * u, 2.5 * u);
  if (shock) p.arc(x, y - 21 * u, 10 * u, 3 * u, 200, 340, 4 * u);
};

/** shaggy feather body: feather tufts round the lower edge, a few feather strokes inside, ink ring */
const body = (p: Pen, cx: number, cy: number, a: number, b: number, light: number, seed: number, rot: number) => {
  const B: Blob = { a, b, nTop: 2.1, nBot: 2.0, egg: 0.08, asym: 0.05, rot, noise: 0.018, seed };
  const pts = blobPts(cx, cy, B, 96);
  // shaggy hem: little rounded tufts hanging off the lower half
  for (let i = 0; i < 9; i++) {
    const t = Math.PI * (0.12 + 0.76 * (i / 8)), x = cx + Math.cos(t) * a * 0.92, y = cy + Math.sin(t) * b * 0.95;
    p.ell(x, y + 10, 26 + 8 * rnd(seed, i), 32 + 10 * rnd(seed, i + 9), FEATHER, 8, 0, 360, 15 * (i - 4));
  }
  p.shadedFill(pts, FEATHER_LT, FEATHER, light, a, 0.5, 0.55, 1.1);
  p.clip(pts, () => {
    for (let i = 0; i < 7; i++) {
      const x = cx - a * 0.6 + (a * 1.2 * i) / 6, y = cy - b * 0.15 + 40 * Math.sin(i * 1.7 + seed);
      p.arc(x, y, 34, 22, 20, 160, 6, mul(FEATHER, [0.72, 0.72, 0.78]));
    }
  });
  p.inkRing(pts, 13, thickAngle(light));
};

const legPair = (p: Pen, hips: [P2, P2], feet: [P2, P2], knees: [P2, P2], toeDir: number, near: number) => {
  [0, 1].forEach((i) => {
    const col = i === near ? LEG : mul(LEG, [0.78, 0.78, 0.84]);
    limb(p, [hips[i], knees[i], feet[i]], col, 22, 2.6);
    const [fx, fy] = feet[i];
    for (const d of [-28, 0, 28]) p.stroke([[fx, fy], [fx + toeDir * 42 * Math.cos((d * Math.PI) / 180), fy + 8 + 6 * Math.sin((d * Math.PI) / 180)]], 9 + 4, INK);
    for (const d of [-28, 0, 28]) p.stroke([[fx, fy], [fx + toeDir * 42 * Math.cos((d * Math.PI) / 180), fy + 8 + 6 * Math.sin((d * Math.PI) / 180)]], 9, col);
  });
};

/** side view, facing screen-right */
export const emuSide = (p: Pen, o: EmuOpts = {}) => {
  const { phase = 0, mode = "run", expr = "calm", light = DEF_LIGHT, seed = 1, blink = 0, look = 0.4 } = o;
  const two = Math.PI * 2, run = mode === "run", walk = mode === "walk", peck = mode === "peck";
  const bob = run ? 22 * Math.cos(2 * two * phase) : walk ? 8 * Math.cos(2 * two * phase) : 0;
  const cx = 222, cy = 640 + bob, a = 196, b = 168, lean = run ? -0.12 : 0;
  // legs: stance foot slides back, swing foot arcs forward; knee (the bird's ankle) bends backward
  const S = run ? 270 : walk ? 130 : 0, lift = run ? 80 : 40;
  const foot = (ph: number): P2 => {
    const c = (((phase + ph) % 1) + 1) % 1;
    if (S === 0) return [cx + (ph ? 30 : -30), 960];
    if (c < 0.5) return [cx + 40 + S / 2 - S * (c / 0.5), 960];
    const s = (c - 0.5) / 0.5;
    return [cx + 40 - S / 2 + S * s, 960 - lift * Math.sin(Math.PI * s)];
  };
  const hips: [P2, P2] = [[cx + 10, cy + 110], [cx + 34, cy + 115]];
  const feet: [P2, P2] = [foot(0.5), foot(0)];
  const knees = feet.map((f, i) => { const h = hips[i]; return [(h[0] + f[0]) / 2 - 34, (h[1] + f[1]) / 2 + 6] as P2; }) as [P2, P2];
  legPair(p, hips, feet, knees, 1, 1);
  // neck: forward and low when running, upright when standing, down when pecking
  const base: P2 = [cx + a * 0.6, cy - b * 0.55];
  const head: P2 = run ? [cx + a + 28, cy - 325] : peck ? [cx + a + 60, 850] : [cx + a - 20, cy - 395 + 6 * Math.sin(phase * two)];
  const mid: P2 = run ? [cx + a - 20, cy - 215] : peck ? [cx + a + 90, cy - 40] : [cx + a - 48, cy - 250];
  const neck = curve(base, mid, head, 14);
  limb(p, neck, NECK, 70, 2.8);
  // feathered lower neck: a shaggy taper that grows out of the body
  for (let i = 0; i < 6; i++) { const [x, y] = neck[i], r = 54 - 6 * i; p.ell(x, y, r, r * 0.9, FEATHER, 8); }
  for (let i = 0; i < 6; i++) { const [x, y] = neck[i], r = 54 - 6 * i - 8; p.ell(x, y, r, r * 0.9, FEATHER, 0); }
  body(p, cx, cy, a, b, light, seed, lean);
  // head + beak + eye
  const u = 4.3, hx = head[0], hy = head[1];
  const ang = peck ? 1.1 : run ? 0.25 : 0;
  const beakTip: P2 = [hx + 134 * Math.cos(ang), hy + 134 * Math.sin(ang) + 14], beakTop: P2 = [hx + 62 * Math.cos(ang) + 26 * Math.sin(ang), hy + 62 * Math.sin(ang) - 16 * Math.cos(ang)], beakBot: P2 = [hx + 62 * Math.cos(ang) - 34 * Math.sin(ang), hy + 62 * Math.sin(ang) + 40 * Math.cos(ang)];
  p.poly([beakTop, beakTip, beakBot], BEAK, 8);
  p.shadedFill(ellPts(hx, hy, 98, 86), mix(HEADF, NECK, 0.35), HEADF, light, 98);
  p.ell(hx, hy, 98, 86, null, 12);
  p.dot(beakTip[0] - 30 * Math.cos(ang), beakTip[1] - 30 * Math.sin(ang) - 2, 3.5); // nostril
  emuEye(p, hx + 22, hy - 12, u, expr, look, blink, 1);
};

/** front view, facing the lens */
export const emuFront = (p: Pen, o: EmuOpts = {}) => {
  const { phase = 0, mode = "stand", expr = "calm", light = DEF_LIGHT, seed = 1, blink = 0, look = 0, hat = false } = o;
  const two = Math.PI * 2, bob = mode === "walk" ? 8 * Math.cos(2 * two * phase) : 0;
  const cx = 300, cy = 665 + bob, a = 205, b = 172;
  const feet: [P2, P2] = [[cx - 60, 960 - (mode === "walk" ? 30 * Math.max(0, Math.sin(two * phase)) : 0)], [cx + 60, 960 - (mode === "walk" ? 30 * Math.max(0, Math.sin(two * phase + Math.PI)) : 0)]];
  const hips: [P2, P2] = [[cx - 60, cy + 110], [cx + 60, cy + 110]];
  const knees: [P2, P2] = [[cx - 74, cy + 210], [cx + 74, cy + 210]];
  [0, 1].forEach((i) => {
    limb(p, [hips[i], knees[i], feet[i]], LEG, 22, 2.6);
    const [fx, fy] = feet[i];
    for (const d of [-40, 0, 40]) { const tx = fx + 30 * Math.sin((d * Math.PI) / 180), ty = fy + 22; p.stroke([[fx, fy], [tx, ty]], 13, INK); p.stroke([[fx, fy], [tx, ty]], 9, LEG); }
  });
  const head: P2 = [cx + 8 * Math.sin(phase * two), cy - 385];
  const neck: P2[] = [[cx, cy - b * 0.5], [cx + 4, cy - 240], head];
  limb(p, neck, NECK, 78, 2.8);
  for (let i = 0; i < 5; i++) { const y = cy - b * 0.55 - i * 30, r = 84 - 8 * i; p.ell(cx, y, r, r * 0.85, FEATHER, 8); p.ell(cx, y, r - 8, r * 0.85 - 8, FEATHER, 0); }
  body(p, cx, cy, a, b, light, seed, 0);
  const u = 4.4, [hx, hy] = head;
  p.shadedFill(ellPts(hx, hy, 124, 100), mix(HEADF, NECK, 0.35), HEADF, light, 124);
  p.ell(hx, hy, 124, 100, null, 12);
  for (const s of [-1, 1]) emuEye(p, hx + s * 56, hy - 20, u, expr, look, blink, s);
  // beak pointing at the lens: a short rounded wedge seen nose-on
  p.ell(hx, hy + 52, 36, 29, BEAK, 8);
  p.dot(hx - 12, hy + 46, 4.5, "#1c1a19"); p.dot(hx + 12, hy + 46, 4.5, "#1c1a19");
  if (hat) { p.g.save(); p.g.translate(hx, hy); p.g.scale(1.45, 1.45); emuHat(p, 0, 0); p.g.restore(); }
};

/** the slouch hat a soldier lost, perched on an emu's head (front view, head centre hx, hy) */
export const emuHat = (p: Pen, hx: number, hy: number) => {
  const col = "#8f7a52";
  p.ell(hx - 66, hy - 74, 18, 40, mul(col, [0.85, 0.85, 0.85]), 7, 0, 360, -12); // pinned-up side
  p.poly([[hx - 62, hy - 48], [hx - 56, hy - 100], [hx - 22, hy - 124], [hx + 22, hy - 124], [hx + 56, hy - 100], [hx + 62, hy - 48]], col, 9);
  p.band([[hx - 60, hy - 64], [hx + 60, hy - 64]], "#4a3a28", 14, 2);
  p.ell(hx + 6, hy - 48, 104, 15, mul(col, [0.92, 0.92, 0.92]), 9);
};

/** farmyard chicken, side view facing right, 600 x 1000 card (small: ~0.5 m) */
export const chicken = (p: Pen, phase = 0, light = DEF_LIGHT) => {
  const two = Math.PI * 2, bob = 10 * Math.cos(2 * two * phase), cx = 300, cy = 820 + bob;
  for (const ph of [0, 0.5]) { // legs
    const s = Math.sin(two * (phase + ph)), fx = cx + 50 * s, fy = 965 - 25 * Math.max(0, Math.cos(two * (phase + ph)));
    limb(p, [[cx + 10, cy + 50], [fx, fy]], "#e3a33a", 10, 2);
    p.stroke([[fx, fy], [fx + 26, fy + 2]], 8, "#e3a33a");
  }
  p.ell(cx - 60, cy - 50, 40, 60, "#f4efe6", 8, 0, 360, -30); // tail
  p.shadedFill(ellPts(cx, cy, 95, 72), "#ffffff", "#d9d3e4", light, 95); p.ell(cx, cy, 95, 72, null, 9);
  p.ell(cx - 10, cy + 6, 45, 28, "#ece6dc", 6, 0, 360, -10); // wing
  const hx = cx + 80, hy = cy - 85;
  p.ell(hx - 6, hy - 44, 22, 18, "#e2403a", 6); p.ell(hx + 14, hy - 40, 16, 14, "#e2403a", 6); // comb
  p.shadedFill(ellPts(hx, hy, 44, 46), "#ffffff", "#d9d3e4", light, 44); p.ell(hx, hy, 44, 46, null, 9);
  p.poly([[hx + 36, hy - 8], [hx + 72, hy + 4], [hx + 36, hy + 16]], "#f2b23a", 6);
  p.ell(hx + 30, hy + 30, 9, 15, "#e2403a", 5); // wattle
  eyeBall(p, hx + 10, hy - 8, 2.2, 0.6, "#ffffff", 0, 0.5, 13, 14); // panicked little eye
};

/** cartoon kangaroo for the coat of arms, standing on its tail, facing screen-right, 600 x 1000 card */
export const kangaroo = (p: Pen, light = DEF_LIGHT) => {
  const FUR = "#c98a55", BELLY = "#efcf9f";
  limb(p, curve([250, 760], [130, 870], [40, 960], 12), FUR, 60, 2.6); // tail
  p.ell(330, 950, 120, 26, FUR, 9, 0, 360, 4); // long foot
  const body = blobPts(300, 640, { a: 120, b: 230, nTop: 2.2, nBot: 2.1, egg: 0.25, asym: 0, rot: -0.22, noise: 0.006, seed: 3 });
  p.shadedFill(body, FUR, mul(FUR, [0.7, 0.68, 0.76]), light, 120);
  p.clip(body, () => p.ell(345, 650, 60, 170, BELLY, 0, 0, 360, -12));
  p.inkRing(body, 11, thickAngle(light));
  p.ell(290, 860, 90, 100, FUR, 9); // haunch
  limb(p, [[380, 560], [440, 610], [470, 590]], FUR, 22, 2.6); limb(p, [[370, 590], [420, 650], [450, 640]], FUR, 22, 2.6); // arms
  const hx = 385, hy = 395;
  for (const [dx, r] of [[-40, -0.35], [-5, -0.1]]) p.ell(hx + dx, hy - 95, 26, 62, FUR, 9, 0, 360, (r * 180) / Math.PI); // ears
  p.shadedFill(ellPts(hx, hy, 80, 66), FUR, mul(FUR, [0.75, 0.72, 0.8]), light, 80);
  p.ell(hx + 70, hy + 22, 50, 32, FUR, 0); p.ell(hx, hy, 80, 66, null, 10); p.ell(hx + 70, hy + 22, 50, 32, null, 9, -70, 110);
  p.dot(hx + 112, hy + 14, 9); // nose
  eyeBall(p, hx + 24, hy - 12, 2.6, 0.7, FUR, 0.35, 0.9);
  p.arc(hx + 86, hy + 34, 16, 8, 20, 150, 5); // proud little smile
};

/** coat-of-arms style shield (our own simplified design: six coloured panels with simple badges, gold rim) on 1000 x 1100 */
export const shield = (p: Pen) => {
  const pts: P2[] = [];
  for (let i = 0; i <= 40; i++) { const t = i / 40; pts.push([100 + 800 * t, 120]); }
  for (let i = 0; i <= 40; i++) { const a = (i / 40) * Math.PI; pts.push([500 + 400 * Math.cos(a), 640 + 420 * Math.sin(a) * (i < 20 ? 1 : 1)]); }
  p.poly(pts, "#e8c45a", 30);
  p.clip(pts, () => {
    const cols = ["#c8342f", "#2f5fa8", "#f3efe2", "#2c7a4b", "#e8a33a", "#7a4aa0"];
    for (let k = 0; k < 6; k++) {
      const x = 140 + (k % 3) * 240, y = 160 + Math.floor(k / 3) * 450;
      p.poly([[x, y], [x + 240, y], [x + 240, y + 450], [x, y + 450]], cols[k], 8);
      const bx = x + 120, by = y + (k < 3 ? 225 : 180);
      if (k % 3 === 0) p.ell(bx, by, 60, 60, "#e8c45a", 7);
      else if (k % 3 === 1) p.poly([[bx, by - 70], [bx + 60, by + 50], [bx - 60, by + 50]], "#f3efe2", 7);
      else p.poly([[bx - 55, by - 55], [bx + 55, by - 55], [bx + 55, by + 55], [bx - 55, by + 55]], "#c8342f", 7);
    }
  });
  p.poly(pts, null, 18);
};

/** seven-pointed gold star on 500 x 500 */
export const star7 = (p: Pen) => {
  const pts: P2[] = [];
  for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 110 : 230; pts.push([250 + r * Math.cos(a), 250 + r * Math.sin(a)]); }
  p.poly(pts, "#f2cf4a", 16);
};
