// Character design options sheet: six different looks for the same cast (major, soldier, emu), numbered for picking.
import { chicken, kangaroo, shield } from "../src/videos/emu/emudraw";
import { Pen, blobPts, ellPts, curve, mul, mix, shade, taper, rnd, P2 } from "../src/videos/bridge/toon";
type Eye = "lid" | "gloss" | "dot" | "hidden" | "googly" | "square";
type Style = { name: string; hw: number; hh: number; hn: number; hegg: number; bw: number; bh: number; bn: number; begg: number; leg: number; lw: number; arm: number; ol: number; ink: string; eye: Eye; es: number;
  nose: "button" | "potato" | "long" | "none"; clay?: boolean; onePiece?: boolean; boot: number; emu: { bw: number; bh: number; neck: number; nw: number; hw: number; hh: number; leg: number; bill: number }; bg: [string, string] };
const INK = "#241726";
const S: Style[] = [
  { name: "CHUNKY", hw: 135, hh: 122, hn: 2.1, hegg: -0.08, bw: 135, bh: 135, bn: 2.4, begg: 0.14, leg: 95, lw: 30, arm: 1, ol: 13, ink: INK, eye: "lid", es: 1, nose: "button", boot: 1, emu: { bw: 150, bh: 130, neck: 130, nw: 52, hw: 80, hh: 68, leg: 110, bill: 1 }, bg: ["#8cc4ee", "#e9b26d"] },
  { name: "GIANT HEAD", hw: 200, hh: 172, hn: 2.3, hegg: 0.04, bw: 96, bh: 92, bn: 2.4, begg: 0.12, leg: 52, lw: 30, arm: 0.72, ol: 11, ink: "#3a2030", eye: "gloss", es: 1.5, nose: "none", boot: 0.95, emu: { bw: 108, bh: 92, neck: 40, nw: 50, hw: 140, hh: 120, leg: 70, bill: 1.2 }, bg: ["#ffd9a8", "#d98e5b"] },
  { name: "TALL AND LANKY", hw: 78, hh: 98, hn: 2.2, hegg: -0.05, bw: 74, bh: 118, bn: 2.6, begg: 0.05, leg: 300, lw: 17, arm: 1.5, ol: 8, ink: INK, eye: "googly", es: 0.95, nose: "long", boot: 1.35, emu: { bw: 120, bh: 96, neck: 300, nw: 24, hw: 56, hh: 48, leg: 260, bill: 1.5 }, bg: ["#b9dfc4", "#e0c27a"] },
  { name: "BLOCKY", hw: 132, hh: 112, hn: 6.5, hegg: 0, bw: 128, bh: 128, bn: 7, begg: 0, leg: 105, lw: 46, arm: 0.95, ol: 14, ink: "#1d1a2a", eye: "square", es: 1, nose: "none", boot: 1.15, emu: { bw: 140, bh: 112, neck: 130, nw: 56, hw: 78, hh: 64, leg: 110, bill: 1.1 }, bg: ["#a9c9f5", "#d9a06a"] },
  { name: "BEAN WITH A BIG NOSE", hw: 118, hh: 105, hn: 2.2, hegg: 0, bw: 138, bh: 225, bn: 2.7, begg: 0.13, leg: 72, lw: 24, arm: 0.85, ol: 12, ink: INK, eye: "hidden", es: 1, nose: "potato", onePiece: true, boot: 1.25, emu: { bw: 165, bh: 150, neck: 90, nw: 66, hw: 78, hh: 72, leg: 60, bill: 1.7 }, bg: ["#f6cfa0", "#c9764f"] },
  { name: "SOFT CLAY (NO OUTLINES)", hw: 142, hh: 130, hn: 2.15, hegg: -0.02, bw: 122, bh: 124, bn: 2.3, begg: 0.16, leg: 90, lw: 42, arm: 0.95, ol: 0, ink: "#3b2a2e", eye: "dot", es: 1.1, nose: "button", clay: true, boot: 1.15, emu: { bw: 148, bh: 128, neck: 125, nw: 50, hw: 84, hh: 72, leg: 105, bill: 1.1 }, bg: ["#a7d8e8", "#eebd84"] },
];
const L = -2.2; // light from the upper left
/** surface detail drawn inside a shape; placed relative to the shape, so it never swims between animation frames */
type Tex = "" | "cloth" | "felt" | "skin" | "leather" | "feather";
let TEX: Tex = "";
const withTex = (t: Tex, fn: () => void) => { const o = TEX; TEX = t; fn(); TEX = o; };
const texture = (p: Pen, pts: P2[], c: string) => {
  const X = pts.map((q) => q[0]), Y = pts.map((q) => q[1]), x0 = Math.min(...X), x1 = Math.max(...X), y0 = Math.min(...Y), y1 = Math.max(...Y), w = x1 - x0, h = y1 - y0, dk = mul(c, [0.68, 0.64, 0.68]), lt = mix(c, "#fff3d8", 0.42), g = p.g;
  p.clip(pts, () => {
    g.save();
    if (TEX === "cloth") { g.globalAlpha = 0.3; for (let t = -h; t < w; t += 5) { p.stroke([[x0 + t, y0], [x0 + t + h, y1]], 1.3, dk); p.stroke([[x0 + t + 2.5, y1], [x0 + t + 2.5 + h, y0]], 1.1, lt); } }
    if (TEX === "feather") { const n = Math.round((w * h) / 62); for (let i = 0; i < n; i++) { const v = i / n, x = x0 + w * rnd(3, i), y = y0 + h * v, L_ = 15 + 13 * rnd(5, i), sw = (x - (x0 + x1) / 2) / w * 14; g.globalAlpha = 0.62; p.stroke(curve([x, y - L_ * 0.5], [x + sw * 0.2, y], [x + sw, y + L_ * 0.5], 3), 1.8 + 1.8 * rnd(7, i), [dk, lt, dk, shade(c, 1.2), mix(c, "#2a1c1c", 0.5)][Math.floor(rnd(9, i) * 5)]); } }
    if (TEX === "felt" || TEX === "leather" || TEX === "skin") { const n = Math.round((w * h) / (TEX === "skin" ? 260 : 34)); for (let i = 0; i < n; i++) { g.globalAlpha = TEX === "skin" ? 0.16 : 0.32; p.dot(x0 + w * rnd(11, i), y0 + h * rnd(13, i), TEX === "skin" ? 2.2 : 0.9 + 1.1 * rnd(17, i), rnd(19, i) < 0.5 ? dk : lt); } }
    g.globalAlpha = TEX === "feather" ? 0.16 : 0.26; p.stroke(ellPts((x0 + x1) / 2 + w * 0.035, (y0 + y1) / 2 + h * 0.045, w * 0.46, h * 0.46, 188, 268), Math.min(w, h) * 0.05, "#fff6e0"); // soft sun glint, upper left
    g.restore();
  });
};
/** dashed stitching along a line */
const stitch = (p: Pen, pts: P2[], col: string, w = 2.4, gap = 8) => { let d = 0; for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], L_ = Math.hypot(b[0] - a[0], b[1] - a[1]); for (let q = gap - (d % gap); q < L_; q += gap) { const t0 = q / L_, t1 = Math.min(1, (q + gap * 0.5) / L_); p.stroke([[a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0], [a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1]], w, col); } d += L_; } };
/** short rounded bands across a limb between two fractions of its length (sleeve folds, leg wraps, scales) */
const bands = (p: Pen, pts: P2[], w: number, col: string, f0: number, f1: number, n: number, lw = 3, bow = 4) => { for (let k = 0; k < n; k++) { const f = (f0 + ((f1 - f0) * k) / Math.max(1, n - 1)) * (pts.length - 1), i = Math.min(pts.length - 2, Math.floor(f)), t = f - i, a = pts[i], b = pts[i + 1], x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t, L_ = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, ux = (b[0] - a[0]) / L_, uy = (b[1] - a[1]) / L_, r_ = w * 0.46; p.stroke(curve([x - uy * r_, y + ux * r_], [x + ux * bow, y + uy * bow], [x + uy * r_, y - ux * r_], 5), lw, col); } };
const solid = (p: Pen, s: Style, pts: P2[], c: string, R: number) => {
  if (s.clay) { p.shadedFill(pts, shade(c, 1.06), mul(c, [0.66, 0.6, 0.66]), L, R, 0.35, 0.35, 1.45); return; }
  p.shadedFill(pts, c, mul(c, [0.72, 0.7, 0.78]), L, R, 0.42, 0.95, 1.1); if (TEX) texture(p, pts, c); p.poly(pts, null, s.ol);
};
const limb = (p: Pen, s: Style, pts: P2[], c: string, w: number) => {
  if (s.ol) p.stroke(pts, w + s.ol * 1.7, s.ink); p.stroke(pts, w, s.clay ? mul(c, [0.86, 0.83, 0.86]) : c);
  p.stroke(pts.map(([x, y]) => [x - w * 0.24, y] as P2), w * 0.2, mix(c, "#fff3d8", 0.24)); p.stroke(pts.map(([x, y]) => [x + w * 0.32, y] as P2), w * 0.24, mul(c, [0.82, 0.79, 0.84]));
};
const oval = (p: Pen, s: Style, x: number, y: number, rx: number, ry: number, c: string, rot = 0) => solid(p, s, ellPts(x, y, rx, ry, 0, 360, rot), c, Math.max(rx, ry));
const blob = (cx: number, cy: number, a: number, b: number, n: number, egg: number) => blobPts(cx, cy, { a, b, nTop: n, nBot: n, egg, asym: 0, rot: 0, noise: 0, seed: 1 }, 96);

/** animation state for the cut-outs: blink 0..1, look override -1..1, shock = wide eyes */
let BLINK = 0, LOOK: number | null = null, SHOCK = false;
const eyes = (p: Pen, s: Style, cx: number, y: number, gap: number, k: number, look: number, mood: "stern" | "worry" | "smug", lidCol: string) => {
  look = LOOK ?? look; if (SHOCK) s = { ...s, es: s.es * 1.28 };
  if (BLINK > 0 && lidCol === "none") lidCol = "#b57c53";
  const q = k * s.es;
  for (const d of [-1, 1]) {
    const x = cx + d * gap;
    if (s.eye === "gloss") {
      p.ell(x, y, 27 * q, 33 * q, "#ffffff", 7); p.ell(x + look * 5, y + 3, 19 * q, 25 * q, mood === "smug" ? "#c9822e" : "#5a8f9c", 0); p.ell(x + look * 5, y + 4, 12 * q, 17 * q, INK, 0);
      p.ell(x + look * 5 - 7 * q, y - 9 * q, 7 * q, 8 * q, "#ffffff", 0); p.ell(x + look * 5 + 7 * q, y + 12 * q, 3.6 * q, 4 * q, "#ffffff", 0);
    } else if (s.eye === "dot") { p.ell(x + look * 3, y, 11 * q, 15 * q, "#33242a", 0); p.ell(x + look * 3 - 4 * q, y - 6 * q, 4 * q, 4.5 * q, "#ffffff", 0); }
    else if (s.eye === "googly") { const X = cx + d * 21 * q; p.ell(X, y, 21 * q, 25 * q, "#ffffff", 6); p.ell(X + look * 8 + 3, y + 3, 6 * q, 7 * q, INK, 0); }
    else if (s.eye === "square") { p.poly([[x - 21, y - 19], [x + 21, y - 19], [x + 21, y + 19], [x - 21, y + 19]], "#ffffff", 7); p.poly([[x - 7 + look * 8, y - 8], [x + 9 + look * 8, y - 8], [x + 9 + look * 8, y + 14], [x - 7 + look * 8, y + 14]], INK, 0); }
    else if (s.eye === "lid" || lidCol !== "none") { p.ell(x, y, 21 * q, 25 * q, "#ffffff", 6.5); p.ell(x + look * 6, y + 3, 13 * q, 15 * q, INK, 0); p.ell(x + look * 6, y + 4, 10.5 * q, 12.5 * q, mood === "smug" ? "#c8842c" : "#7a4a2a", 0); p.ell(x + look * 6, y + 3, 7 * q, 8.5 * q, INK, 0); p.ell(x + look * 6 - 4 * q, y - 3, 4 * q, 4 * q, "#ffffff", 0); p.ell(x + look * 6 + 5 * q, y + 9 * q, 2 * q, 2 * q, "#ffffff", 0); }
    if (lidCol !== "none" && s.eye !== "dot" && (mood !== "worry" || BLINK > 0) && !(SHOCK && !BLINK)) { // half lid
      const X = s.eye === "googly" ? cx + d * 21 * q : x, rx = (s.eye === "gloss" ? 27 : 21) * (s.eye === "square" ? 1 : q), ry = (s.eye === "gloss" ? 33 : 25) * (s.eye === "square" ? 0.8 : q), cut = y + ry * (mood === "worry" ? -1 + 1.95 * BLINK : -0.16 + 1.1 * BLINK);
      const pts = ellPts(X, y, rx + 1, ry + 1);
      const box: P2[] = [[X - rx - 4, y - ry - 4], [X + rx + 4, y - ry - 4], [X + rx + 4, cut], [X - rx - 4, cut]];
      if (s.eye === "square") p.poly(box, lidCol, 0); else p.clip(pts, () => p.poly(box, lidCol, 0));
      p.stroke([[X - rx - 2, cut], [X + rx + 2, cut]], 7, s.ink);
    }
    if (mood !== "smug") { const X = s.eye === "googly" ? cx + d * 23 * q : x, by = y - (s.eye === "gloss" ? 48 : s.eye === "dot" ? 30 : 38) * (s.eye === "square" ? 1 : q); const t = mood === "stern" ? 9 : -9;
      if (s.eye !== "hidden") taper(p, [X - d * 20 * k, by + t], [X + d * 20 * k, by - t * 0.4], 11, 6, s.clay ? "#5a3a26" : s.ink); }
  }
};
const hat = (p: Pen, s: Style, cx: number, top: number, hw: number, c: string, low: number, pin = true, straw = false) => withTex("felt", () => {
  const yb = top + low, w = hw * 0.8, h = hw * 0.72, sq = s.hn > 5;
  if (pin) oval(p, s, cx - hw * 1.02, yb - h * 0.36, hw * 0.2, h * 0.5, shade(c, 0.86), -8); // pinned-up side
  const cr: P2[] = sq ? [[cx - w, yb], [cx - w, yb - h], [cx + w, yb - h], [cx + w, yb]] : [[cx - w, yb], ...curve([cx - w, yb], [cx - w * 0.92, yb - h * 0.8], [cx - w * 0.38, yb - h * 1.02], 8), [cx, yb - h * 0.9], ...curve([cx + w * 0.38, yb - h * 1.02], [cx + w * 0.92, yb - h * 0.8], [cx + w, yb], 8)];
  solid(p, s, cr, c, w); p.clip(cr, () => p.stroke([[cx - w * 1.1, yb - h * 0.14], [cx + w * 1.1, yb - h * 0.14]], h * 0.26, "#5a3b26")); if (s.ol) p.poly(cr, null, s.ol);
  oval(p, s, cx + hw * 0.1, yb, hw * 1.28, hw * (s.clay ? 0.17 : 0.13), shade(c, 0.95), 1.5);
  if (pin) oval(p, s, cx - hw * 1.02, yb - h * 0.42, hw * 0.075, hw * 0.075, "#e8bf4a");
  const br = ellPts(cx + hw * 0.1, yb, hw * 1.19, hw * 0.085, 8, 172, 1.5); stitch(p, br, mix(c, "#fff3d8", 0.5), 2.2, 9);
  p.clip(cr, () => { stitch(p, [[cx - w * 1.05, yb - h * 0.25], [cx + w * 1.05, yb - h * 0.25]], "#a8794f", 2.2, 9); stitch(p, [[cx - w * 1.05, yb - h * 0.05], [cx + w * 1.05, yb - h * 0.05]], "#a8794f", 2.2, 9); p.stroke(curve([cx - w * 0.3, yb - h * 0.94], [cx, yb - h * 0.62], [cx + w * 0.3, yb - h * 0.94], 10), 5, mul(c, [0.72, 0.68, 0.72])); p.stroke(curve([cx + w * 0.5, yb - h * 0.8], [cx + w * 0.44, yb - h * 0.55], [cx + w * 0.58, yb - h * 0.34], 8), 4, mul(c, [0.76, 0.72, 0.76])); });
  if (straw) { const dk = mul(c, [0.68, 0.6, 0.5]), lt = mix(c, "#fff6d0", 0.55), rim = ellPts(cx + hw * 0.1, yb, hw * 1.28, hw * 0.13, 0, 360, 1.5);
    p.clip(cr, () => { for (let k = 0; k < 9; k++) { const y = yb - h * (0.3 + k * 0.085); for (let i = -14; i < 15; i++) { const x = cx + (i + (k % 2) / 2) * w * 0.08; p.stroke([[x, y], [x + w * 0.05, y - h * 0.05]], 2.6, (i + k) % 2 ? dk : lt); } } p.stroke([[cx - w * 1.1, yb - h * 0.14], [cx + w * 1.1, yb - h * 0.14]], h * 0.24, "#b23a30"); for (const q of [0.04, 0.24]) stitch(p, [[cx - w * 1.05, yb - h * q], [cx + w * 1.05, yb - h * q]], "#f0b9a0", 2.2, 9); }); p.poly(cr, null, s.ol);
    p.clip(rim, () => { for (let i = 0; i < 90; i++) { const a = (i / 90) * Math.PI * 2; p.stroke([[cx + hw * 0.1 + Math.cos(a) * hw * 0.98, yb + Math.sin(a) * hw * 0.095], [cx + hw * 0.1 + Math.cos(a + 0.05) * hw * 1.26, yb + Math.sin(a + 0.05) * hw * 0.128]], 2.6, i % 2 ? dk : lt); } }); p.poly(rim, null, s.ol * 0.8);
    p.clip(ellPts(cx + hw * 0.1, yb - 3, hw * 1.27, hw * 0.12, 180, 360, 1.5), () => p.stroke([[cx - w, yb - 4], [cx + w, yb - 4]], h * 0.12, "#8f2c26")); for (const [q, l] of [[-1.2, 14], [-1.02, 10], [1.3, 12], [1.12, 9]]) p.stroke([[cx + hw * q, yb + 3], [cx + hw * q + (q < 0 ? -l : l), yb + l]], 3, dk); } // loose straws
});
type ManOpts = { coat?: string; skin?: string; pants?: string; hat?: string; stache?: boolean; arms?: "down" | "wave" | "up" | "salute"; armT?: number; step?: number; mood?: "stern" | "worry"; mouth?: "zig" | "o" | "smile" | "frown"; cap?: "beret" | "helmet" | "side"; pin?: boolean; straw?: boolean; bib?: string; plaid?: string; hair?: string; stubble?: boolean; top?: "lab" | "apron" | "tee"; num?: string; tie?: string; do?: "short" | "long"; glasses?: boolean; band?: string; gear?: boolean };
/** other tops, drawn inside the body shape: white lab coat, dress with apron, running shirt with a number */
const tops = {
  lab: (p: Pen, s: Style, cx: number, by: number, bw: number, bh: number, o: ManOpts) => {
    const t = by - bh * 1.05, dk = "#9fa8b4", v: P2[] = [[cx - bw * 0.5, t], [cx + bw * 0.5, t], [cx, by + bh * 0.12]];
    p.poly(v, "#cfe0ee", 6); for (let i = 0; i < 9; i++) p.stroke([[cx - bw * 0.5 + i * bw * 0.125, t], [cx - bw * 0.5 + i * bw * 0.125, by]], 2, "#a8c0d6");
    p.poly([[cx - 15, by - bh * 0.74], [cx + 15, by - bh * 0.74], [cx + 20, by - bh * 0.18], [cx, by + bh * 0.06], [cx - 20, by - bh * 0.18]], o.tie ?? "#a03a3a", 6); for (const q of [0.6, 0.42, 0.24]) p.stroke([[cx - 15, by - bh * q], [cx + 15, by - bh * q - 12]], 4, "#f0d9a0");
    for (const d of [-1, 1]) { const l: P2[] = [[cx + d * bw * 0.34, t], [cx + d * bw * 0.64, by - bh * 0.62], [cx + d * bw * 0.44, by - bh * 0.46], [cx + d * bw * 0.52, by - bh * 0.36], [cx + d * 5, by + bh * 0.16]]; p.poly(l, "#ffffff", 6); stitch(p, l.slice(1).map(([x, y]) => [x - d * 9, y - 5] as P2), dk, 2, 8); }
    p.stroke([[cx, by + bh * 0.14], [cx, by + bh]], 5, dk); for (const q of [0.28, 0.54]) { p.ell(cx + 14, by + bh * q, 8, 8, "#e6ebf0", 4); p.dot(cx + 14, by + bh * q, 2, dk); }
    for (const d of [-1, 1]) { const x = cx + d * bw * 0.56, y = by + bh * 0.42; p.poly([[x - 30, y], [x + 30, y], [x + 28, y + 44], [x - 28, y + 44]], "#f4f7fa", 5); stitch(p, [[x - 24, y + 9], [x + 24, y + 9]], dk, 2, 7); }
    const x = cx + bw * 0.52, y = by - bh * 0.2; p.poly([[x - 21, y], [x + 21, y], [x + 19, y + 34], [x - 19, y + 34]], "#f4f7fa", 5); for (const [q, c] of [[-9, "#3f6fb0"], [1, "#c23d34"], [10, "#2a2a33"]] as [number, string][]) { p.stroke([[x + q, y + 4], [x + q, y - 17]], 8, s.ink); p.stroke([[x + q, y + 2], [x + q, y - 15]], 4, c); }
  },
  apron: (p: Pen, s: Style, cx: number, by: number, bw: number, bh: number, o: ManOpts) => {
    const c = o.coat!, lt = mix(c, "#fff6e0", 0.75), A = "#fbf3e0", dk = "#c9b793", w = by - bh * 0.02; for (let i = -6; i < 7; i++) for (let j = -6; j < 7; j++) { const x = cx + (i + (j & 1) / 2) * 27, y = by + j * 24; p.dot(x, y, 5, lt); }
    for (const d of [-1, 1]) p.stroke(curve([cx + d * bw * 0.32, by - bh * 0.42], [cx + d * bw * 0.4, by - bh * 0.8], [cx + d * bw * 0.36, by - bh * 1.1], 8), 22, A);
    const f: P2[] = [[cx - bw * 0.4, by - bh * 0.5], [cx + bw * 0.4, by - bh * 0.5], [cx + bw * 0.46, w], [cx + bw * 0.86, by + bh * 0.3], [cx + bw * 0.74, by + bh * 1.1], [cx - bw * 0.74, by + bh * 1.1], [cx - bw * 0.86, by + bh * 0.3], [cx - bw * 0.46, w]]; withTex("cloth", () => { p.poly(f, A, 0); texture(p, f, A); }); p.poly(f, null, 7);
    p.stroke([[cx - bw * 1.1, w + 6], [cx + bw * 1.1, w + 6]], 26, s.ink); p.stroke([[cx - bw * 1.1, w + 6], [cx + bw * 1.1, w + 6]], 15, "#e58a7a"); stitch(p, [[cx - bw, w + 6], [cx + bw, w + 6]], "#fff6e0", 2.4, 9);
    for (const d of [-1, 1]) { const x = cx + d * bw * 0.36, y = by + bh * 0.38; p.poly([[x - 28, y], [x + 28, y], [x + 24, y + 38], [x, y + 46], [x - 24, y + 38]], shade(A, 0.96), 5); stitch(p, [[x - 22, y + 9], [x + 22, y + 9]], "#e58a7a", 2.4, 8); for (const q of [0, 1, 2, 3, 4]) p.dot(x + Math.cos(q * 1.257) * 7, y + 24 + Math.sin(q * 1.257) * 7, 4.4, "#e58a7a"); p.dot(x, y + 24, 4, "#f0c040"); }
    for (const q of [-0.2, 0.05, 0.25]) p.stroke(curve([cx + bw * q, w + 24], [cx + bw * q * 1.1, w + 44], [cx + bw * q * 1.3, w + 60], 6), 3, dk);
  },
  tee: (p: Pen, s: Style, cx: number, by: number, bw: number, bh: number, o: ManOpts) => {
    const lt = mix(o.coat!, "#ffffff", 0.7); for (const d of [-1, 1]) for (const q of [0.78, 0.9]) p.stroke(curve([cx + d * bw * q * 0.8, by - bh], [cx + d * bw * q * 1.06, by], [cx + d * bw * q * 0.9, by + bh], 10), 7, lt);
    p.poly([[cx - 66, by - bh * 0.34], [cx + 66, by - bh * 0.34], [cx + 66, by + bh * 0.36], [cx - 66, by + bh * 0.36]], "#fffdf6", 6); p.poly([[cx - 63, by - bh * 0.32], [cx + 63, by - bh * 0.32], [cx + 63, by - bh * 0.14], [cx - 63, by - bh * 0.14]], "#c23d34", 0);
    for (const x of [-56, 56]) for (const y of [-0.28, 0.3]) p.ell(cx + x, by + bh * y, 4, 4, "#cfd4d8", 2.5); const g = p.g; g.fillStyle = s.ink; g.font = "bold 58px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.num ?? "", cx, by + bh * 0.12);
    p.poly([[cx - bw * 1.2, by + bh * 0.62], [cx + bw * 1.2, by + bh * 0.62], [cx + bw * 1.2, by + bh * 1.2], [cx - bw * 1.2, by + bh * 1.2]], o.pants!, 7); p.stroke([[cx, by + bh * 0.66], [cx, by + bh]], 4, mul(o.pants!, [0.6, 0.6, 0.66]));
  },
};
/** hair instead of a hat: combed fringe with strands, optional sweatband */
const hairdo = (p: Pen, s: Style, cx: number, hy: number, hw: number, hh: number, o: ManOpts) => {
  const c = o.hair!, f: P2[] = [...ellPts(cx, hy - 4, hw * 1.05, hh * 1.1, 178, 362), ...curve([cx + hw * 0.98, hy - hh * 0.1], [cx + hw * 0.72, hy - hh * 0.36], [cx - hw * 0.35, hy - hh * 0.62], 12), ...curve([cx - hw * 0.35, hy - hh * 0.62], [cx - hw * 0.8, hy - hh * 0.36], [cx - hw * 0.98, hy - hh * 0.08], 10)];
  solid(p, s, f, c, hw); p.clip(f, () => { for (let i = 0; i < 46; i++) { const t = i / 45, x = cx - hw * 1.02 + 2.04 * hw * t; p.stroke(curve([cx - hw * 0.4 + (x - cx) * 0.25, hy - hh * 1.1], [x * 0.7 + cx * 0.3, hy - hh * 0.95], [x, hy - hh * (0.2 + 0.5 * Math.sin(Math.PI * t))], 8), 3, i % 3 ? mul(c, [0.72, 0.7, 0.72]) : mix(c, "#fff0d0", 0.35)); } }); p.poly(f, null, s.ol);
  if (o.band) { const b = ellPts(cx, hy - hh * 0.12, hw * 1.04, hh * 0.62, 202, 338); p.stroke(b, 34, s.ink); p.stroke(b, 21, o.band); stitch(p, b, "#ffffff", 2.4, 9); }
};
/** checked cloth inside the current clip */
const checks = (p: Pen, x0: number, y0: number, x1: number, y1: number, c: string, gap = 27) => { const g = p.g; g.save(); g.globalAlpha = 0.5; for (let x = x0; x < x1; x += gap) { p.stroke([[x, y0], [x, y1]], 10, c); p.stroke([[x + gap / 2, y0], [x + gap / 2, y1]], 2, "#f6e3b8"); } for (let y = y0; y < y1; y += gap) { p.stroke([[x0, y], [x1, y]], 10, c); p.stroke([[x0, y + gap / 2], [x1, y + gap / 2]], 2, "#f6e3b8"); } g.restore(); };
/** denim dungarees over the shirt */
const dungarees = (p: Pen, s: Style, cx: number, by: number, bw: number, bh: number, c: string) => {
  const dk = mul(c, [0.6, 0.6, 0.68]), lt = "#e6b765", top = by - bh * 0.3, w = by + bh * 0.16;
  for (const d of [-1, 1]) { const a = curve([cx + d * bw * 0.4, top + 8], [cx + d * bw * 0.52, by - bh * 0.7], [cx + d * bw * 0.5, by - bh * 1.05], 8); p.stroke(a, 38, s.ink); p.stroke(a, 27, c); for (const q of [-8, 8]) stitch(p, a.map(([x, y]) => [x + q, y] as P2), lt, 2.4, 8); }
  const f: P2[] = [[cx - bw * 0.5, top], [cx + bw * 0.5, top], ...curve([cx + bw * 0.52, w - 12], [cx + bw * 0.62, w], [cx + bw * 1.2, w + 2], 8), [cx + bw * 1.2, by + bh * 1.2], [cx - bw * 1.2, by + bh * 1.2], ...curve([cx - bw * 1.2, w + 2], [cx - bw * 0.62, w], [cx - bw * 0.52, w - 12], 8)];
  withTex("cloth", () => { p.poly(f, c, 0); texture(p, f, c); }); p.poly(f, null, 8);
  stitch(p, [[cx - bw * 0.46, top + 10], [cx + bw * 0.46, top + 10]], lt, 2.6, 9); p.stroke([[cx - bw, w + 14], [cx + bw, w + 14]], 3.4, dk); stitch(p, [[cx - bw, w + 21], [cx + bw, w + 21]], lt, 2.4, 9);
  p.stroke([[cx, w + 16], [cx, by + bh]], 4, dk); stitch(p, [[cx + 8, w + 22], [cx + 8, by + bh]], lt, 2.4, 9);
  const k: P2[] = [[cx - 36, top + 24], [cx + 36, top + 24], [cx + 36, w - 14], [cx, w - 2], [cx - 36, w - 14]]; p.poly(k, shade(c, 1.1), 6); stitch(p, [...k.map(([x, y]) => [cx + (x - cx) * 0.8, y + (y < by - 20 ? 7 : -7)] as P2)], lt, 2.2, 8); p.stroke([[cx + 14, top + 24], [cx + 14, w - 12]], 2.6, dk);
  p.stroke([[cx - 20, top + 32], [cx - 24, top + 4]], 11, s.ink); p.stroke([[cx - 20, top + 30], [cx - 24, top + 8]], 6, "#e9a23a"); // pencil
  for (const d of [-1, 1]) { p.stroke(curve([cx + d * bw * 0.34, w + 24], [cx + d * bw * 0.46, w + 60], [cx + d * bw * 1.05, w + 62], 8), 4, dk); stitch(p, curve([cx + d * bw * 0.4, w + 26], [cx + d * bw * 0.5, w + 54], [cx + d * bw * 1.02, w + 55], 10), lt, 2.4, 8); p.ell(cx + d * bw * 0.4, top + 14, 10, 10, "#e8bf4a", 5); p.dot(cx + d * bw * 0.4 - 3, top + 11, 2.6, "#fff0b8"); }
  const q: P2[] = [[cx - bw * 0.62, by + bh * 0.62], [cx - bw * 0.26, by + bh * 0.58], [cx - bw * 0.24, by + bh * 0.86], [cx - bw * 0.58, by + bh * 0.88]]; p.poly(q, "#b8574a", 5); p.clip(q, () => checks(p, cx - bw, by, cx, by + bh, "#7a2f2a", 15)); stitch(p, [...q, q[0]], "#f6e3b8", 2.6, 9); // knee patch
};
/** outdoorsman: checked shirt, leather strap, red scarf, binoculars and a rope on the belt; drawn inside the body shape */
const gear = (p: Pen, s: Style, cx: number, by: number, bw: number, bh: number) => {
  const st: P2[] = [[cx + bw * 0.8, by - bh * 0.72], [cx - bw * 0.86, by + bh * 0.22]]; p.stroke(st, 24, s.ink); p.stroke(st, 14, "#7a4d2c"); for (const q of [-4.5, 4.5]) stitch(p, st.map(([x, y]) => [x + q * 0.5, y + q] as P2), "#c99a66", 1.8, 7);
  const y0 = by - bh * 0.62, k: P2[] = [[cx - bw * 0.62, y0 - 34], [cx + bw * 0.62, y0 - 34], [cx + bw * 0.3, y0 + 14], [cx + 3, y0 + 40], [cx - bw * 0.3, y0 + 14]]; withTex("cloth", () => solid(p, { ...s, ol: 7 }, k, "#c9382e", 60));
  p.clip(k, () => { for (let i = -5; i < 6; i++) for (let j = -2; j < 4; j++) { const x = cx + (i + (j & 1) / 2) * 17, y = y0 + j * 13; p.dot(x, y, 2.6, "#fff0dc"); } for (const d of [-1, 1]) p.stroke(curve([cx + d * bw * 0.5, y0 - 20], [cx + d * 20, y0 - 2], [cx + d * 5, y0 + 18], 8), 3, "#8c211c"); });
  const y = by - bh * 0.2; for (const d of [-1, 1]) { p.stroke(curve([cx + d * bw * 0.46, by - bh * 0.72], [cx + d * bw * 0.36, by - bh * 0.4], [cx + d * 14, y + 4], 8), 6, "#3b2618"); // binoculars on a cord
    const x = cx + d * 16; p.poly([[x - 9, y - 2], [x + 9, y - 2], [x + 12, y + 14], [x + 14, y + 34], [x - 14, y + 34], [x - 12, y + 14]], "#3a3a44", 5); p.stroke([[x - 6, y + 4], [x - 9, y + 27]], 3, "#7d8290"); p.stroke([[x - 9, y + 13], [x + 10, y + 13]], 2.4, "#c9a24a"); p.ell(x, y + 35, 13, 6, "#7fb4c9", 4); p.ell(x - 4, y + 34, 4, 2, "#e8f7ff", 0); }
  p.poly([[cx - 6, y + 7], [cx + 6, y + 7], [cx + 6, y + 20], [cx - 6, y + 20]], "#55565f", 3.5); p.dot(cx, y + 13, 2.6, "#d9b04c");
  const rx = cx - bw * 0.6, ry = by + bh * 0.52; for (const q of [0, 1, 2]) { p.ell(rx + q * 2, ry + q * 3, 21 - q * 3, 27 - q * 4, null as unknown as string, 9); p.stroke(ellPts(rx + q * 2, ry + q * 3, 21 - q * 3, 27 - q * 4, 0, 360), 5.5, q % 2 ? "#b98f55" : "#dcb67c"); } stitch(p, ellPts(rx, ry, 21, 27, 0, 360), "#8d6636", 2.4, 6); p.stroke([[rx - 9, ry - 32], [rx + 9, ry - 32]], 9, "#dcb67c");
};
const man = (p: Pen, s: Style, major: boolean, o: ManOpts = {}) => {
  const k = major ? 1.08 : 1, coat = o.coat ?? (major ? "#8f7a4e" : "#a98f5e"), skin = o.skin ?? (major ? "#ffdcbc" : "#c68a5e"), pants = o.pants ?? "#7a6440", stache = o.stache ?? major, mood = o.mood ?? (major ? "stern" : "worry"), mouth = o.mouth ?? (major ? "frown" : "zig"), arms = o.arms ?? (major ? "wave" : "down"), sole = 960, cx = 300;
  const bw = s.bw * k, bh = s.bh, hip = sole - 26 - s.leg, by = hip - bh * 0.86, sh = by - bh * 0.5;
  for (const d of [-1, 1]) { // legs + boots
    const up = o.step === undefined ? 0 : 46 * Math.max(0, d * Math.sin(o.step * Math.PI * 2)), fx = cx + d * bw * 0.44; limb(p, s, curve([cx + d * bw * 0.36, hip], [fx + d * (s.leg > 200 ? 16 : 3), hip + (s.leg - up) / 2], [fx, sole - 22 - up]), pants, s.lw); { const lg = curve([cx + d * bw * 0.36, hip], [fx + d * 3, hip + (s.leg - up) / 2], [fx, sole - 22 - up]); bands(p, lg, s.lw, mul(pants, [0.66, 0.62, 0.68]), 0.3, 0.86, 5, 3, 6); }
    if (o.gear) { const lg: P2[] = [[fx + d * 1, sole - 62 - up], [fx, sole - 20 - up]]; limb(p, s, lg, "#6b432c", s.lw * 1.16); p.stroke([[fx - s.lw * 0.6, sole - 62 - up], [fx + s.lw * 0.6, sole - 62 - up]], 9, "#d9cdb4"); for (const q of [48, 37, 26]) { p.stroke([[fx - 9, sole - q - up], [fx + 9, sole - q + 6 - up]], 2.8, "#e3c89a"); p.stroke([[fx + 9, sole - q - up], [fx - 9, sole - q + 6 - up]], 2.8, "#e3c89a"); } } // tall laced boots
    const bt = blob(fx + d * 14 * s.boot, sole - 15 * s.boot - up, 38 * s.boot, 20 * s.boot, s.bn > 5 ? 6 : 2.3, 0); withTex("leather", () => solid(p, s, bt, "#6b432c", 40)); p.clip(bt, () => { p.stroke([[fx + d * 14 - 44, sole + 1 - up], [fx + d * 14 + 44, sole + 1 - up]], 9, "#33211a"); for (const q of [-9, 0, 9]) p.stroke([[fx + d * 6 + q - 4, sole - 30 - up], [fx + d * 6 + q + 5, sole - 21 - up]], 3, "#e3c89a"); });
  }
  const hand = (x: number, y: number) => { withTex("skin", () => oval(p, s, x, y, s.lw * 0.72 + 6, s.lw * 0.68 + 6, skin)); for (const q of [-7, 1, 9]) p.stroke([[x + q, y + (y > sh ? 8 : -20)], [x + q, y + (y > sh ? 20 : -9)]], 3, mul(skin, [0.72, 0.6, 0.58])); };
  const A = 150 * s.arm, wav = arms === "wave" || arms === "up", T = 30 * (o.armT ?? 0), sw = o.step === undefined ? 0 : 26 * Math.sin(o.step * Math.PI * 2);
  const armL: P2[] = arms === "up" ? curve([cx - bw * 0.78, sh + 26], [cx - bw * 1.0 - A * 0.5, sh + 14], [cx - bw * 0.95 - A * 0.42 + T, sh - A * 0.72], 12) : curve([cx - bw * 0.8, sh + 24], [cx - bw * 1.05 - 26, sh + A * 0.62], [cx - bw * 0.98 - 14, sh + 18 + A - Math.max(0, sw)], 12);
  const armR: P2[] = wav ? curve([cx + bw * 0.78, sh + 26], [cx + bw * 1.0 + A * 0.5, sh + 20], [cx + bw * 0.95 + A * (arms === "up" ? 0.42 : 0.5) + (arms === "up" ? -T : T), sh - A * (arms === "up" ? 0.72 : 0.6)], 12) : curve([cx + bw * 0.8, sh + 24], [cx + bw * 1.05 + 26, sh + A * 0.62], [cx + bw * 0.98 + 14, sh + 18 + A - Math.max(0, -sw)], 12);
  const sleeve = (a: P2[]) => { limb(p, s, a, shade(coat, 0.92), s.lw * 1.04); bands(p, a, s.lw, mul(coat, [0.68, 0.64, 0.7]), 0.4, 0.6, 3, 3, 5); if (o.plaid) { const g = p.g; g.save(); g.globalAlpha = 0.55; bands(p, a, s.lw * 0.98, o.plaid, 0.08, 0.72, 5, 9, 0); p.stroke(a.slice(0, -2), 6, o.plaid); g.restore(); } hand(...a[a.length - 1]); bands(p, a, s.lw * 1.08, mul(coat, [0.6, 0.56, 0.62]), 0.76, 0.76, 1, 4, 3); }; sleeve(armL); if (arms !== "salute") sleeve(armR);
  const body = blob(cx, by, bw, bh, s.bn, s.begg);
  withTex("cloth", () => solid(p, s, body, coat, Math.max(bw, bh)));
  if (o.top) p.clip(body, () => tops[o.top!](p, s, cx, by, bw, bh, o));
  else if (o.bib) p.clip(body, () => { if (o.plaid) checks(p, cx - bw * 1.2 + 6, by - bh * 1.1, cx + bw * 1.2, by + bh, o.plaid); dungarees(p, s, cx, by, bw, bh, o.bib!); });
  else p.clip(body, () => {
    if (o.gear) checks(p, cx - bw * 1.2 + 6, by - bh * 1.1, cx + bw * 1.2, by + bh, o.plaid!);
    const w = hip - bh * (s.onePiece ? 0.42 : 0.62); p.stroke([[cx - bw * 1.2, w], [cx + bw * 1.2, w]], 26, s.clay ? "#5e3f28" : "#5b3f28"); p.poly([[cx - 19, w - 17], [cx + 19, w - 17], [cx + 19, w + 17], [cx - 19, w + 17]], "#e8bf4a", s.ol ? 6 : 0);
    const dk = mul(coat, [0.62, 0.58, 0.64]), lt = mix(coat, "#fff3d8", 0.4);
    p.stroke([[cx - 11, sh - 60], [cx - 11, w - 16]], 3.4, dk); stitch(p, [[cx - 17, sh - 60], [cx - 17, w - 16]], lt, 2.2); // button strip
    for (const d of [-1, 1]) { p.stroke(curve([cx + d * bw * 0.92, w - 12], [cx + d * bw * 0.62, w - 6], [cx + d * bw * 0.52, w - 20], 8), 3.4, dk); p.stroke(curve([cx + d * bw * 0.5, w + 26], [cx + d * bw * 0.42, w + 44], [cx + d * bw * 0.5, w + 66], 8), 3.4, dk); p.stroke(curve([cx + d * bw * 0.2, w + 20], [cx + d * bw * 0.16, w + 32], [cx + d * bw * 0.2, w + 44], 8), 3, dk); } // creases
    stitch(p, [[cx - bw * 1.1, w - 9], [cx + bw * 1.1, w - 9]], "#a8794f", 2.2, 9); stitch(p, [[cx - bw * 1.1, w + 9], [cx + bw * 1.1, w + 9]], "#a8794f", 2.2, 9); for (const q of [38, 52, 66]) p.dot(cx + q, w, 3, "#2f1f18");
    p.poly([[cx - 19, w - 17], [cx + 19, w - 17], [cx + 19, w + 17], [cx - 19, w + 17]], "#e8bf4a", 6); p.poly([[cx - 10, w - 8], [cx + 10, w - 8], [cx + 10, w + 8], [cx - 10, w + 8]], "#5b3f28", 3); p.stroke([[cx - 2, w], [cx + 14, w]], 4, "#fbe08a"); p.stroke([[cx - 14, w - 13], [cx + 8, w - 13]], 3, "#fff0b8");
    if (major) { const sp: P2[] = [[cx - bw * 0.75, sh - 20], [cx + bw * 0.62, w]]; p.stroke(sp, 17, "#6d4a2e"); for (const q of [-5.5, 5.5]) stitch(p, sp.map(([x, y]) => [x - q * 0.6, y + q] as P2), "#b98a5c", 2.2, 9); }
    if (!s.onePiece) for (const y of [0.18, 0.5]) p.dot(cx + 6, sh + (w - sh) * y + 18, 7, "#e8bf4a");
    for (const d of [-1, 1]) if (!s.onePiece || d) p.poly([[cx + d * bw * 0.5 - 22, w - 62], [cx + d * bw * 0.5 + 22, w - 62], [cx + d * bw * 0.5 + 22, w - 26], [cx + d * bw * 0.5 - 22, w - 26]], shade(coat, 0.93), s.ol ? 5 : 0);
    for (const d of [-1, 1]) { const x = cx + d * bw * 0.5; p.poly([[x - 24, w - 64], [x + 24, w - 64], [x + 24, w - 52], [x, w - 45], [x - 24, w - 52]], shade(coat, 1.04), 4); p.dot(x, w - 51, 3.6, "#e8bf4a"); stitch(p, [[x - 17, w - 43], [x - 17, w - 31], [x + 17, w - 31], [x + 17, w - 43]], lt, 2, 7); }
  });
  if (o.gear) p.clip(body, () => gear(p, s, cx, by, bw, bh));
  if (s.ol) p.poly(body, null, s.ol);
  // head (one-piece bean: the face sits on the top of the body)
  const hw = (s.onePiece ? bw * 0.94 : s.hw * k), hh = s.hh, hy = s.onePiece ? by - bh * 0.48 : by - bh - hh * 0.72;
  if (o.do === "long") withTex("feather", () => solid(p, s, blob(cx, hy + hh * 0.2, hw * 1.2, hh * 1.02, 2.6, 0.1), o.hair!, hw));
  if (!s.onePiece) {
    if (s.leg > 200) limb(p, s, [[cx, by - bh + 6], [cx, hy + hh * 0.7]], skin, 34);
    for (const d of [-1, 1]) oval(p, s, cx + d * hw * 0.99, hy + 12, hw * 0.15, hh * 0.22, skin);
    for (const d of [-1, 1]) p.stroke(ellPts(cx + d * hw * 0.99, hy + 12, hw * 0.075, hh * 0.12, d < 0 ? 100 : -80, d < 0 ? 260 : 80), 3.4, mul(skin, [0.7, 0.55, 0.52]));
    for (const d of [-1, 1]) withTex("cloth", () => solid(p, { ...s, ol: 6 }, [[cx, by - bh + 34], [cx + d * 16, by - bh - 8], [cx + d * 74, by - bh - 2], [cx + d * 52, by - bh + 40]], shade(coat, 1.05), 50)); // collar
    withTex("skin", () => solid(p, s, blob(cx, hy, hw, hh, s.hn, s.hegg), skin, hw));
  } else { const f = blob(cx, hy, hw, hh * 1.02, 2.6, 0.02); p.clip(body, () => { p.poly(f, skin, s.ol); }); p.poly(body, null, s.ol); }
  const u = hw / 130, fy = hy + (s.eye === "gloss" ? 22 : 8);
  for (const d of [-1, 1]) p.ell(cx + d * hw * 0.62, fy + 42 * u, 20 * u, 11 * u, "rgba(236,96,96,.3)", 0);
  if (s.eye !== "hidden") eyes(p, s, cx, fy, 47 * u, u, major ? 0.3 : -0.4, mood, mood === "stern" ? mul(skin, [0.93, 0.86, 0.84]) : "none");
  for (const d of [-1, 1]) { for (const [a, b] of [[0.5, 30], [0.62, 24], [0.72, 33], [0.58, 40]]) p.dot(cx + d * hw * a, fy + b * u, 2.3, mul(skin, [0.74, 0.55, 0.48])); p.stroke(curve([cx + d * 30 * u, fy + 33 * u], [cx + d * 46 * u, fy + 39 * u], [cx + d * 62 * u, fy + 32 * u], 8), 2.6, mul(skin, [0.78, 0.64, 0.62])); }
  if (major || o.stubble) for (let i = 0; i < (o.stubble ? 110 : 46); i++) { const a = Math.PI * (0.14 + 0.72 * rnd(41, i)), q = 0.78 + 0.14 * rnd(43, i); p.dot(cx + Math.cos(a) * hw * q, hy + Math.sin(a) * hh * q, 1.7, mul(skin, [0.6, 0.5, 0.48])); } // stubble
  const ny = fy + 28 * u, my = fy + (s.eye === "gloss" ? 74 : 62) * u;
  if (mouth === "zig") { if (s.nose === "potato") p.arc(cx, my + 20, 30, 14, 200, 340, 9, s.ink); else p.stroke([-3, -2, -1, 0, 1, 2, 3].map((i) => [cx + i * 9 * u, my + (stache ? 16 : 0) + (i % 2 ? 5 : -5) * u] as P2), 8, s.ink); }
  if (mouth === "o") p.ell(cx, my + (stache ? 26 : 6), 15 * u, 19 * u, "#6a1f2b", 7);
  if (mouth === "smile") p.arc(cx, my - 8 * u + (stache ? 18 : 0), 26 * u, 16 * u, 15, 165, 8, s.ink);
  if (stache) { // moustache
    const w = s.nose === "potato" ? 78 : 58 * u; for (const d of [-1, 1]) { const m = [[cx, ny + 14 * u], [cx + d * w * 0.55, ny + 6 * u], [cx + d * w, ny + 34 * u], [cx + d * w * 0.4, ny + 40 * u], [cx, ny + 30 * u]] as P2[]; p.poly(m, "#6b4226", s.ol ? 6 : 0); p.stroke(m, 5, "#6b4226"); for (let i = 0; i < 7; i++) { const t = (i + 0.5) / 7; p.stroke(curve([cx + d * w * t * 0.45, ny + (13 + t * 2) * u], [cx + d * w * (t * 0.6 + 0.12), ny + (20 + t * 4) * u], [cx + d * w * (t * 0.62 + 0.2), ny + (33 + t * 2) * u], 5), 2.4, i % 2 ? "#9a6a42" : "#46291a"); } }
    if (mouth === "frown") p.arc(cx, my + 14 * u, 17 * u, 7 * u, 200, 340, 7, s.ink);
  }
  const thin = { ...s, ol: s.ol ? 6 : 0 };
  if (s.nose === "button") oval(p, thin, cx, ny, 13 * u, 11 * u, mul(skin, [1, 0.86, 0.82])); 
  if (s.nose === "long") solid(p, thin, [[cx - 2, ny - 12], ...curve([cx + 14, ny + 2], [cx + 44, ny + 12], [cx + 30, ny + 22], 8), [cx - 6, ny + 22]], mul(skin, [1, 0.88, 0.84]), 30);
  if (s.nose === "potato") oval(p, s, cx, ny - 4, 45, 38, mul(skin, [1, 0.8, 0.76]));
  if (o.hair && !o.do) for (const d of [-1, 1]) for (let i = 0; i < 9; i++) { const y = hy - hh * 0.5 + i * hh * 0.052; p.stroke(curve([cx + d * hw * (0.84 + i * 0.012), y - 12], [cx + d * hw * (0.93 + i * 0.01), y], [cx + d * hw * (0.86 + i * 0.012), y + 17], 5), 6.5, i % 2 ? shade(o.hair, 1.35) : o.hair); }
  if (o.glasses) { for (const d of [-1, 1]) { p.ell(cx + d * 47 * u, fy, 38 * u, 36 * u, "rgba(205,232,245,.28)", 7); p.stroke([[cx + d * 84 * u, fy - 6], [cx + d * hw * 0.98, fy - 12]], 7, s.ink); p.stroke([[cx + d * 47 * u - 18, fy + 6], [cx + d * 47 * u - 4, fy - 16]], 4, "rgba(255,255,255,.75)"); } p.arc(cx, fy - 2, 10 * u, 7 * u, 190, 350, 7, s.ink); }
  if (o.do) hairdo(p, s, cx, hy, hw, hh, o); else if (o.cap) cap(p, s, cx, hy - hh, hw, o.hat ?? "#7d7a4a", hh * 0.42, o.cap); else hat(p, s, cx, hy - hh, hw, o.hat ?? (major ? "#8a744c" : "#a78c5a"), hh * (s.nose === "potato" ? 0.86 : s.eye === "gloss" ? 0.36 : 0.42), o.pin ?? true, o.straw);
  if (o.gear) { const x = cx + hw * 0.62, y = hy - hh * 1.02, f = [...curve([x, y + 16], [x + 4, y - 34], [x + 44, y - 74], 12), ...curve([x + 44, y - 74], [x + 40, y - 20], [x + 9, y + 16], 12)]; p.poly(f, "#3f86a8", 6); p.stroke(curve([x + 5, y + 14], [x + 14, y - 26], [x + 42, y - 70], 10), 2.6, "#e8f3f6"); for (let i = 1; i < 8; i++) p.stroke([[x + 6 + i * 3.6, y + 6 - i * 9], [x + 16 + i * 3.4, y - i * 7.4]], 2, "#245a75"); p.ell(x + 5, y + 15, 7, 7, "#d9b04c", 4); } // feather in the hat band
  if (arms === "salute") sleeve(curve([cx + bw * 0.78, sh + 28], [cx + bw + A * 0.95, sh + 2], [cx + hw * 0.98, hy - hh * 0.22], 14));
};
/** headwear of the Polish soldiers: beret, tin helmet or side cap (no real unit badges) */
const cap = (p: Pen, s: Style, cx: number, top: number, hw: number, c: string, low: number, kind: "beret" | "helmet" | "side") => withTex(kind === "helmet" ? "leather" : "felt", () => {
  const yb = top + low, dk = mul(c, [0.68, 0.64, 0.68]);
  if (kind === "helmet") {
    const d: P2[] = ellPts(cx, yb, hw * 0.88, hw * 0.62, 180, 360);
    solid(p, s, d, c, hw); oval(p, s, cx, yb, hw * 1.26, hw * 0.15, shade(c, 0.94)); p.stroke(ellPts(cx, yb, hw * 1.16, hw * 0.09, 10, 170), 3, mix(c, "#fff3d8", 0.4)); return;
  }
  if (kind === "side") {
    const d: P2[] = [[cx - hw * 0.8, yb], ...curve([cx - hw * 0.84, yb - hw * 0.3], [cx - hw * 0.3, yb - hw * 0.62], [cx + hw * 0.5, yb - hw * 0.72], 12), ...curve([cx + hw * 0.62, yb - hw * 0.7], [cx + hw * 0.86, yb - hw * 0.4], [cx + hw * 0.8, yb], 10)];
    solid(p, s, d, c, hw); p.clip(d, () => { p.stroke(curve([cx - hw * 0.9, yb - hw * 0.12], [cx - hw * 0.1, yb - hw * 0.44], [cx + hw * 0.9, yb - hw * 0.4], 12), 6, dk); stitch(p, [[cx - hw * 0.8, yb - 9], [cx + hw * 0.8, yb - 9]], mix(c, "#fff3d8", 0.5), 2.4, 9); }); p.poly(d, null, s.ol);
    p.ell(cx + hw * 0.34, yb - hw * 0.2, 11, 11, "#e8bf4a", 5); return;
  }
  const d: P2[] = [[cx - hw * 0.84, yb - 12], ...curve([cx - hw * 0.98, yb - hw * 0.5], [cx - hw * 0.4, yb - hw * 0.74], [cx + hw * 0.3, yb - hw * 0.62], 12), ...curve([cx + hw * 0.7, yb - hw * 0.6], [cx + hw * 1.5, yb - hw * 0.36], [cx + hw * 1.16, yb + 2], 12), [cx + hw * 0.82, yb - 10]];
  solid(p, s, d, c, hw); p.clip(d, () => p.stroke(curve([cx + hw * 0.3, yb - hw * 0.5], [cx + hw * 0.8, yb - hw * 0.42], [cx + hw * 0.98, yb - hw * 0.16], 10), 5, dk));
  const b = ellPts(cx, yb - 6, hw * 0.88, 15, 0, 360); withTex("leather", () => solid(p, { ...s, ol: 8 }, b, "#4a3426", hw)); p.ell(cx - hw * 0.4, yb - hw * 0.26, 12, 12, "#e8bf4a", 5);
});
type BearOpts = { cub?: boolean; prop?: "crate" | "shell"; arms?: "down" | "salute" | "up" | "wave" | "carry"; armT?: number; step?: number; mouth?: "smile" | "o" | "grin"; cap?: "beret" | "helmet" | "side"; capC?: string; scarf?: string; bag?: boolean; tag?: boolean; stripes?: number; fur?: string };
/** Wojtek: front view, same line, eyes and textures as the men; cub = big head, tiny body */
const bear = (p: Pen, s: Style, o: BearOpts = {}) => {
  const cub = !!o.cub, F = o.fur ?? "#95623a", LT = mix(F, "#f6dcae", 0.6), DK = mul(F, [0.66, 0.6, 0.64]), PAD = "#4a3030", sole = 960, cx = 300, arms = o.arms ?? "down";
  const bw = cub ? 88 : 166, bh = cub ? 84 : 166, leg = cub ? 34 : 60, lw = cub ? 40 : 66, hip = sole - 24 - leg, by = hip - bh * 0.78, sh = by - bh * 0.5, hw = cub ? 122 : 146, hh = cub ? 104 : 120, hy = by - bh - hh * (cub ? 0.52 : 0.42), u = hw / 130, T = 26 * (o.armT ?? 0);
  const claws = (x: number, y: number, r: number, dn: number) => { for (const q of [-0.5, 0, 0.5]) taper(p, [x + q * r, y + dn * r * 0.62], [x + q * r * 1.1, y + dn * r * 1.12], r * 0.24, r * 0.08, "#2a1a1a"); };
  for (const d of [-1, 1]) {
    const up = o.step === undefined ? 0 : 40 * Math.max(0, d * Math.sin(o.step * Math.PI * 2)), fx = cx + d * bw * 0.5; limb(p, s, [[cx + d * bw * 0.42, hip - 14], [fx, sole - 26 - up]], F, lw);
    withTex("feather", () => oval(p, s, fx + d * lw * 0.1, sole - lw * 0.32 - up, lw * 0.74, lw * 0.42, shade(F, 0.95))); claws(fx + d * lw * 0.1, sole - lw * 0.3 - up, lw * 0.5, 0.55);
  }
  const A = cub ? 92 : 168, end = (d: number, k: "down" | "salute" | "up" | "wave"): P2[] => k === "salute" ? curve([cx + d * bw * 0.8, sh + 30], [cx + d * (bw + A * 0.62), sh + 6], [cx + d * hw * 0.96, hy - hh * 0.3], 14) : k === "down" ? curve([cx + d * bw * 0.8, sh + 24], [cx + d * (bw * 1.1 + 26), sh + A * 0.55], [cx + d * (bw + 6), sh + 14 + A], 14) : curve([cx + d * bw * 0.8, sh + 26], [cx + d * (bw + A * 0.5), sh + 10], [cx + d * (bw + A * 0.34) + T, sh - A * 0.7], 14);
  const arm = (d: number, k: "down" | "salute" | "up" | "wave") => { const a = end(d, k), e = a[a.length - 1]; limb(p, s, a, shade(F, 0.95), lw * 0.94); bands(p, a, lw * 0.9, DK, 0.22, 0.8, 7, 3, 9); withTex("feather", () => oval(p, s, e[0], e[1], lw * 0.6, lw * 0.56, shade(F, 0.95)));
    if (k === "up" || k === "wave") { p.ell(e[0], e[1] + 5, lw * 0.26, lw * 0.2, PAD, 0); for (const q of [-0.32, 0, 0.32]) p.dot(e[0] + q * lw, e[1] - lw * 0.22, lw * 0.09, PAD); } claws(e[0], e[1], lw * 0.46, k === "down" ? 1 : -1); };
  if (arms !== "carry") arm(-1, arms === "up" ? "up" : "down"); if (arms !== "salute" && arms !== "carry") arm(1, arms === "up" ? "up" : arms === "wave" ? "wave" : "down");
  const body = blob(cx, by, bw, bh, 2.25, 0.12); withTex("feather", () => solid(p, s, body, F, bw));
  p.clip(body, () => { const b = blob(cx, by + bh * 0.2, bw * 0.62, bh * 0.68, 2.2, 0.1); withTex("feather", () => { p.poly(b, LT, 0); texture(p, b, LT); }); });
  if (o.bag) { const a: P2[] = [[cx - bw * 0.72, sh - 26], [cx + bw * 0.86, by + bh * 0.42]]; p.clip(body, () => { p.stroke(a, 30, s.ink); p.stroke(a, 19, "#7a5434"); for (const q of [-6, 6]) stitch(p, a.map(([x, y]) => [x - q * 0.6, y + q] as P2), "#c89a68", 2.4, 9); });
    const bx = cx + bw * 0.78, yy = by + bh * 0.52; withTex("cloth", () => solid(p, s, [[bx - 44, yy - 34], [bx + 44, yy - 34], [bx + 40, yy + 44], [bx - 40, yy + 44]], "#9c8a56", 50)); solid(p, { ...s, ol: 7 }, [[bx - 46, yy - 36], [bx + 46, yy - 36], [bx + 40, yy + 2], [bx, yy + 14], [bx - 40, yy + 2]], "#ab9862", 50); p.ell(bx, yy + 5, 7, 7, "#e8bf4a", 4); }
  p.poly(body, null, s.ol); if (o.bag) { /* strap sits under the outline */ }
  if (o.stripes) for (let i = 0; i < o.stripes; i++) { const x = cx - bw * 1.02, y = sh + A * 0.36 + i * 19; p.stroke([[x - 24, y - 9], [x, y + 9], [x + 24, y - 9]], 17, s.ink); p.stroke([[x - 24, y - 9], [x, y + 9], [x + 24, y - 9]], 9, "#f0cf62"); }
  for (const d of [-1, 1]) { withTex("feather", () => oval(p, s, cx + d * hw * 0.78, hy - hh * 0.74, hw * 0.29, hw * 0.29, F)); p.ell(cx + d * hw * 0.78, hy - hh * 0.72, hw * 0.15, hw * 0.15, mix(LT, "#d98b78", 0.45), 0); }
  const head = blob(cx, hy, hw, hh, 2.2, 0.05); withTex("feather", () => solid(p, s, head, F, hw));
  if (o.scarf) { const y = hy + hh * 0.98; withTex("cloth", () => { solid(p, s, [[cx + hw * 0.26, y], [cx + hw * 0.62, y], [cx + hw * 0.7, y + hh * 0.86], [cx + hw * 0.38, y + hh * 0.92]], shade(o.scarf!, 0.92), 60); oval(p, s, cx, y, hw * 0.8, hh * 0.21, o.scarf!); }); }
  if (o.tag) { const y = hy + hh * 0.92, a = ellPts(cx, y - 8, hw * 0.62, hh * 0.3, 14, 166); p.stroke(a, 17, s.ink); p.stroke(a, 8, "#d8c07a"); p.ell(cx, y + hh * 0.36, 20, 24, "#e8bf4a", 7); p.stroke([[cx - 8, y + hh * 0.33], [cx + 8, y + hh * 0.33]], 3.4, "#8a6420"); p.stroke([[cx - 8, y + hh * 0.42], [cx + 8, y + hh * 0.42]], 3.4, "#8a6420"); }
  const fy = hy - 4 * u, my = hy + 44 * u; for (const d of [-1, 1]) p.ell(cx + d * hw * 0.64, fy + 40 * u, 20 * u, 11 * u, "rgba(236,96,96,.3)", 0);
  withTex("feather", () => solid(p, { ...s, ol: 7 }, blob(cx, my, 56 * u, 41 * u, 2.2, 0.08), LT, 56 * u));
  eyes(p, s, cx, fy - 8 * u, 47 * u, u, 0, "smug", "none"); for (const d of [-1, 1]) taper(p, [cx + d * 32 * u, fy - 48 * u], [cx + d * 64 * u, fy - 43 * u], 11, 6, s.ink);
  p.poly(blob(cx, my - 20 * u, 20 * u, 14 * u, 2.4, -0.15), "#33211f", 5); p.ell(cx - 6 * u, my - 25 * u, 6 * u, 3.4 * u, "#8d7672", 0); p.stroke([[cx, my - 6 * u], [cx, my + 8 * u]], 6, s.ink);
  if (o.mouth === "o") p.ell(cx, my + 18 * u, 12 * u, 14 * u, "#6a1f2b", 6);
  else if (o.mouth === "grin") { const m = ellPts(cx, my + 7 * u, 27 * u, 23 * u, 0, 180); p.poly(m, "#6a1f2b", 6); p.clip(m, () => p.ell(cx, my + 28 * u, 15 * u, 9 * u, "#e5787c", 0)); }
  else for (const d of [-1, 1]) p.arc(cx + d * 12 * u, my + 6 * u, 13 * u, 10 * u, 10, 170, 6, s.ink);
  if (o.cap) cap(p, s, cx, hy - hh, hw * 0.74, o.capC ?? "#7d7a4a", hh * 0.3, o.cap);
  if (arms === "salute") arm(1, "salute");
  if (arms === "carry") { // crate or shell hugged in front of the belly
    const shell = o.prop === "shell", y = by + 6, W = shell ? 172 : 138, H = shell ? 46 : 66;
    if (o.prop === "shell") { const b: P2[] = [[cx - W, y - H], [cx + W * 0.35, y - H], ...curve([cx + W * 0.35, y - H], [cx + W * 0.95, y - H * 0.8], [cx + W * 1.3, y], 10), ...curve([cx + W * 1.3, y], [cx + W * 0.95, y + H * 0.8], [cx + W * 0.35, y + H], 10), [cx - W, y + H]]; solid(p, s, b, "#d9a441", W); p.clip(b, () => { p.stroke([[cx - W * 0.82, y - H], [cx - W * 0.82, y + H]], 12, "#9b6d22"); p.poly([[cx + W * 0.3, y - H - 9], [cx + W * 1.5, y - H - 9], [cx + W * 1.5, y + H + 9], [cx + W * 0.3, y + H + 9]], "#6d7a4a", 6); }); p.poly(b, null, s.ol); }
    else { const b: P2[] = [[cx - W, y - H], [cx + W, y - H], [cx + W, y + H], [cx - W, y + H]]; solid(p, s, b, "#c48f52", W); p.clip(b, () => { for (const q of [-0.34, 0.33]) p.stroke([[cx - W, y + H * q], [cx + W, y + H * q]], 5, "#7b522b"); for (let i = 0; i < 26; i++) p.stroke([[cx - W + 2 * W * rnd(61, i), y - H + 2 * H * rnd(63, i)], [cx - W + 2 * W * rnd(61, i) + 34, y - H + 2 * H * rnd(63, i) + 2]], 2, "#a4733f"); for (const d of [-1, 1]) { p.stroke([[cx + d * W * 0.8, y - H], [cx + d * W * 0.8, y + H]], 30, s.ink); p.stroke([[cx + d * W * 0.8, y - H], [cx + d * W * 0.8, y + H]], 21, "#a87440"); } const g = p.g; g.fillStyle = s.ink; g.font = "bold 42px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("AMMO", cx, y + 1); }); p.poly(b, null, s.ol); }
    for (const d of [-1, 1]) { const a = curve([cx + d * bw * 0.84, sh + 24], [cx + d * (bw * 1.04 + 44), y - 6], [cx + d * W * (shell ? 0.42 : 0.86), y + H * (shell ? 1.05 : 0.72)], 14); limb(p, s, a, shade(F, 0.95), lw * 0.94); bands(p, a, lw * 0.9, DK, 0.2, 0.8, 7, 3, 9); const e = a[a.length - 1]; withTex("feather", () => oval(p, s, e[0], e[1], lw * 0.62, lw * 0.52, shade(F, 0.95))); for (const q of [-0.5, 0, 0.5]) taper(p, [e[0] - d * lw * 0.3, e[1] + q * 26], [e[0] - d * lw * 0.62, e[1] + q * 30], 8, 3, "#2a1a1a"); }
  }
};
const emu = (p: Pen, s: Style) => {
  const e = s.emu, sole = 960, cx = 300, F = "#6e5848", D = "#4a3b33", NK = "#8fa8cf", LEG = "#9a8c78", hip = sole - 16 - e.leg, by = hip - e.bh * 0.8, hy = by - e.bh * 0.8 - e.neck - e.hh * 0.5;
  for (const d of [-1, 1]) {
    const x = cx + d * e.bw * 0.36; limb(p, s, [[x, hip - 10], [x + d * 12, hip + e.leg * 0.45], [x + d * 2, sole - 8]], LEG, Math.max(12, s.lw * 0.6)); bands(p, [[x, hip - 10], [x + d * 12, hip + e.leg * 0.45], [x + d * 2, sole - 8]], 18, "#5f5346", 0.25, 0.92, 9, 2.6, 3);
    for (const t of [-26, 2, 30]) limb(p, s, [[x + d * 2, sole - 10], [x + d * 2 + t, sole + 4]], LEG, 10);
  }
  limb(p, s, curve([cx, by - e.bh * 0.5], [cx + (e.neck > 200 ? 36 : 8), (by + hy) / 2], [cx, hy], 14), NK, e.nw);
  bands(p, [[cx, by - e.bh * 0.9], [cx, hy + e.hh * 0.5]], e.nw, "#6a82ad", 0.35, 1, 6, 3, 5); withTex("feather", () => { for (let i = 0; i < 4; i++) oval(p, s, cx, by - e.bh * (0.72 + i * 0.13), e.nw * (1.35 - i * 0.17), e.nw * 0.62, F); });
  withTex("feather", () => { for (let i = 0; i < 9; i++) { const a = Math.PI * (0.08 + 0.84 * (i / 8)); oval(p, s, cx + Math.cos(a) * e.bw * 0.93, by + Math.sin(a) * e.bh * 0.93, 27, 33, D, (i - 4) * -12); } });
  const bd = blob(cx, by, e.bw, e.bh, s.bn > 5 ? 5 : 2.15, 0.06); withTex("feather", () => solid(p, s, bd, F, e.bw));
  p.clip(bd, () => { for (let r = 0; r < 3; r++) for (let i = -3; i < 4; i++) p.arc(cx + (i + (r % 2) / 2) * e.bw * 0.34, by - e.bh * 0.35 + r * e.bh * 0.38, 20, 14, 15, 165, 5, D); });
  if (s.ol) p.poly(bd, null, s.ol);
  for (const t of [-22, 0, 24]) limb(p, s, curve([cx + t * 0.3, hy - e.hh * 0.8], [cx + t * 0.6, hy - e.hh - 16], [cx + t * 1.3, hy - e.hh - 30]), D, 7); // tuft
  withTex("felt", () => solid(p, s, blob(cx, hy, e.hw, e.hh, s.hn > 5 ? 6 : 2.1, 0), "#5b5f6b", e.hw));
  const u = e.hw / 88; const st = s.eye === "hidden" ? { ...s, eye: "lid" as Eye } : s;
  eyes(p, st, cx, hy - 10 * u, 36 * u, u * 0.92, -0.6, "smug", "#3d3a42");
  if (s.eye === "dot") for (const d of [-1, 1]) p.stroke([[cx + d * 36 * u - 20 * u, hy - 22 * u], [cx + d * 36 * u + 20 * u, hy - 22 * u]], 8, "#2e2a30");
  const bl = e.bill, bw = 24 * u * bl; const b: P2[] = [...curve([cx - bw, hy + 24 * u], [cx - bw * 0.8, hy + 42 * u * bl], [cx, hy + 52 * u * bl], 8), ...curve([cx, hy + 52 * u * bl], [cx + bw * 0.8, hy + 42 * u * bl], [cx + bw, hy + 24 * u], 8), [cx, hy + 14 * u]];
  solid(p, s, b, "#e09a3e", bw * 1.4); p.stroke(curve([cx - bw * 0.7, hy + 34 * u * bl], [cx, hy + 39 * u * bl], [cx + bw * 0.8, hy + 28 * u * bl]), 5, mix("#e09a3e", INK, 0.7));
};
/** side view facing right: run / walk / peck; the head and its smug eye match the front view */
const emuS = (p: Pen, s: Style, ph: number, mode: "run" | "walk" | "peck" | "stand", shock = false) => {
  const e = s.emu, sole = 960, F = "#6e5848", D = "#4a3b33", NK = "#8fa8cf", LEG = "#9a8c78", T = Math.PI * 2, run = mode === "run", mv = run || mode === "walk";
  const bob = mv ? (run ? 15 : 6) * Math.cos(2 * T * ph) : 0, cx = 270, by = sole - 16 - e.leg - e.bh * 0.8 + bob, S = run ? 200 : 100;
  const foot = (o: number): P2 => { const c = (((ph + o) % 1) + 1) % 1; if (!mv) return [cx + (o ? 34 : -20), sole]; return c < 0.5 ? [cx + 20 + S / 2 - S * c * 2, sole] : [cx + 20 - S / 2 + S * (c - 0.5) * 2, sole - (run ? 74 : 34) * Math.sin(Math.PI * (c - 0.5) * 2)]; };
  [0.5, 0].forEach((o, i) => { const f = foot(o), c = i ? LEG : mul(LEG, [0.78, 0.76, 0.82]), h: P2 = [cx + (i ? 16 : -6), by + e.bh * 0.7]; limb(p, s, [h, [(h[0] + f[0]) / 2 - 26, (h[1] + f[1]) / 2 + 4], [f[0], f[1] - 8]], c, 19); bands(p, [h, [(h[0] + f[0]) / 2 - 26, (h[1] + f[1]) / 2 + 4], [f[0], f[1] - 8]], 19, mul(c, [0.62, 0.6, 0.62]), 0.3, 0.92, 8, 2.6, 3); for (const t of [-14, 12, 34]) limb(p, s, [[f[0], f[1] - 8], [f[0] + t, f[1] + 3]], c, 10); });
  const hx = mode === "peck" ? cx + 218 : cx + (run ? 190 : 128), hy = mode === "peck" ? sole - 92 + 10 * Math.sin(T * ph * 2) : by - (run ? 205 : 262) + bob * 0.5;
  const base: P2 = [cx + e.bw * 0.55, by - e.bh * 0.42], mid: P2 = mode === "peck" ? [cx + 236, by - 40] : [cx + (run ? 118 : 92), by - 150], nk = curve(base, mid, [hx, hy], 14);
  limb(p, s, nk, NK, e.nw); for (let i = 0; i < 5; i++) oval(p, s, nk[i][0], nk[i][1], e.nw * (1.15 - i * 0.12), e.nw * (1.05 - i * 0.1), F); bands(p, nk, e.nw, "#6a82ad", 0.45, 0.92, 6, 3, 5);
  withTex("feather", () => { for (let i = 0; i < 9; i++) { const a = Math.PI * (0.1 + 0.95 * (i / 8)); oval(p, s, cx + Math.cos(a) * e.bw * 0.95, by + Math.sin(a) * e.bh * 0.93, 27, 33, D, (i - 4) * -12); } });
  const bd = blobPts(cx, by, { a: e.bw * 1.06, b: e.bh, nTop: 2.15, nBot: 2.15, egg: 0.05, asym: 0, rot: run ? -0.1 : 0, noise: 0, seed: 1 }, 96); withTex("feather", () => solid(p, s, bd, F, e.bw));
  p.clip(bd, () => { for (let r = 0; r < 3; r++) for (let i = -3; i < 4; i++) p.arc(cx + (i + (r % 2) / 2) * e.bw * 0.34, by - e.bh * 0.35 + r * e.bh * 0.38, 20, 14, 15, 165, 5, D); }); p.poly(bd, null, s.ol);
  const w = run ? -26 : 0; for (const t of [-20, 0, 20]) limb(p, s, curve([hx + t * 0.3 - 10, hy - e.hh * 0.8], [hx + t * 0.6 - 14 + w * 0.5, hy - e.hh - 14], [hx + t - 20 + w, hy - e.hh - 24]), D, 7);
  const dn = mode === "peck" ? 0.95 : 0.08, B = (x: number, y: number): P2 => [hx + x * Math.cos(dn) - y * Math.sin(dn), hy + x * Math.sin(dn) + y * Math.cos(dn)];
  solid(p, s, [B(58, -14), ...curve(B(76, -14), B(112, -4), B(122, 12), 6), ...curve(B(122, 12), B(90, 26), B(56, 26), 6)], "#e09a3e", 40); p.stroke([B(66, 9), B(112, 11)], 5, mix("#e09a3e", INK, 0.7));
  withTex("felt", () => solid(p, s, blob(hx, hy, e.hw * 0.96, e.hh, 2.1, 0), "#5b5f6b", e.hw));
  const X = hx + 24, Y = hy - 10, q = shock ? 1.35 : 1; p.ell(X, Y, 20 * q, 24 * q, "#ffffff", 6.5); p.ell(X + 7, Y + 3, (shock ? 6 : 10) * q, (shock ? 7 : 12) * q, INK, 0); p.dot(X + 4, Y - 2, 3.6, "#fff");
  if (!shock) { const cut = Y - 3 + 27 * BLINK; p.clip(ellPts(X, Y, 21, 25), () => p.poly([[X - 26, Y - 30], [X + 26, Y - 30], [X + 26, cut], [X - 26, cut]], "#3d3a42", 0)); p.stroke([[X - 22, cut], [X + 22, cut]], 7, s.ink); }
};
const CW = 1000, CH = 760, c = document.createElement("canvas"); c.width = CW * 2; c.height = CH * 3; document.body.style.margin = "0"; document.body.appendChild(c);
const g = c.getContext("2d")!;
S.forEach((s, i) => {
  g.save(); g.translate((i % 2) * CW, Math.floor(i / 2) * CH); g.beginPath(); g.rect(0, 0, CW, CH); g.clip();
  const sky = g.createLinearGradient(0, 0, 0, 660); sky.addColorStop(0, s.bg[0]); sky.addColorStop(1, "#fff4dc"); g.fillStyle = sky; g.fillRect(0, 0, CW, CH); g.fillStyle = s.bg[1]; g.fillRect(0, 620, CW, 140);
  [[190, 0], [500, 1], [815, 2]].forEach(([x, k]) => { g.fillStyle = "rgba(60,30,30,.22)"; g.beginPath(); g.ellipse(x, 717, 120, 18, 0, 0, 7); g.fill(); g.save(); const z = i === 1 ? 0.6 : 0.72; g.translate(x - 300 * z, 720 - 965 * z); g.scale(z, z); const p = new Pen(g); if (k === 2) emu(p, s); else man(p, s, k === 0); g.restore(); });
  g.fillStyle = INK; g.beginPath(); g.arc(62, 62, 42, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "bold 54px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(String(i + 1), 62, 65);
  g.fillStyle = INK; g.font = "bold 38px sans-serif"; g.textAlign = "left"; g.fillText(s.name, 122, 64);
  g.strokeStyle = "#fff"; g.lineWidth = 10; g.strokeRect(0, 0, CW, CH); g.restore();
});
(window as any).done = true;
/** transparent single-character cut-out for the 3D scenes: card(style 0-5, "major" | "soldier" | "emu") */
(window as any).card = (i: number, who: string, blink = 0, look: number | null = null, shock = false) => {
  BLINK = blink; LOOK = look; SHOCK = shock;
  const k = document.createElement("canvas"); k.width = 1320; k.height = 2000; const q = k.getContext("2d")!; q.translate(60, 0); q.scale(2, 2); const p = new Pen(q);
  if (who === "emu") emu(p, S[i]); else man(p, S[i], who === "major"); return k.toDataURL("image/png");
};

/** any pose: spec = { who, blink, look, shock, phase, mode, hat, ...ManOpts } on the same 1320 x 2000 cut-out */
(window as any).pose = (q: any) => {
  BLINK = q.blink ?? 0; LOOK = q.look ?? null; SHOCK = !!q.shock; const st = S[0], k = document.createElement("canvas"), sh = q.who === "shield" || q.who === "badge"; k.width = sh ? 1000 : 1320; k.height = sh ? 1100 : 2000; const g = k.getContext("2d")!;
  if (q.who === "badge") { // the company badge: our own simple drawing of a bear with a shell
    const p = new Pen(g), F = (r: number, c: string, o = 0) => p.poly(ellPts(500, 550, r, r, 0, 360, 0, 90), c, o); F(480, "#e0b04a", 16); F(420, "#8e2f2a", 12); F(396, "#f0e2bd", 0); for (let i = 0; i < 32; i++) p.dot(500 + Math.cos(i * Math.PI / 16) * 450, 550 + Math.sin(i * Math.PI / 16) * 450, 11, "#a87820");
    g.save(); g.beginPath(); g.arc(500, 550, 392, 0, 7); g.clip(); g.translate(500 - 312 * 1.24, 560 - 662 * 1.24); g.scale(1.24, 1.24); bear(new Pen(g), st, { arms: "carry", prop: "shell" }); g.restore(); return k.toDataURL("image/png"); }
  if (sh) { shield(new Pen(g)); return k.toDataURL("image/png"); }
  g.translate(60, 0); g.scale(2, 2); const p = new Pen(g);
  if (q.who === "emuS") emuS(p, st, q.phase ?? 0, q.mode, SHOCK); else if (q.who === "chicken") chicken(p, q.phase ?? 0); else if (q.who === "kangaroo") kangaroo(p); else if (q.who === "bear") bear(p, st, q);
  else if (q.who === "emu") { emu(p, st); if (q.hat) hat(p, st, 300, 436 - 62, 88, "#a78c5a", 26); } else man(p, st, q.who === "major", q);
  return k.toDataURL("image/png");
};
