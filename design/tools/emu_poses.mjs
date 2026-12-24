// all extra cut-outs for the full short -> <outdir>/<name>.png
import { build } from "esbuild"; import fs from "node:fs"; import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)(process.env.PW || "playwright");
const r = await build({ entryPoints: ["tools/options.ts"], bundle: true, write: false, format: "iife" }), J = {}, B = [0, 0.5, 1];
for (let k = 0; k < 8; k++) { const phase = k / 8; J[`emuR_${k}`] = { who: "emuS", mode: "run", phase }; J[`emuX_${k}`] = { who: "emuS", mode: "run", phase, shock: true }; J[`emuW_${k}`] = { who: "emuS", mode: "walk", phase }; J[`chicken_${k}`] = { who: "chicken", phase };
  J[`majorM_${k}`] = { who: "major", arms: "down", step: phase }; J[`soldierM_${k}`] = { who: "soldier", step: phase }; J[`gunnerM_${k}`] = { who: "soldier", skin: "#f3c79f", step: phase }; if (k < 4) J[`emuP_${k}`] = { who: "emuS", mode: "peck", phase: k / 4 }; }
const F = { A: { coat: "#5f8fc4", hat: "#e0c678", pants: "#54607e", skin: "#ffdcbc" }, B: { coat: "#c2503f", hat: "#cfa967", pants: "#6b5846", skin: "#f3c79f", stache: true }, C: { coat: "#76964a", hat: "#a87c50", pants: "#4c5a72", skin: "#a9704a" } };
for (const f in F) { for (const t of [-1, 1]) J[`farmer${f}_${t < 0 ? 0 : 1}`] = { who: "soldier", ...F[f], arms: "up", armT: t, mouth: "o", shock: true }; J[`farmer${f}_z`] = { who: "soldier", ...F[f], arms: "wave", mouth: "zig" }; }
B.forEach((blink, i) => { J[`majorQ_${i}`] = { who: "major", arms: "down", mood: "worry", mouth: "o", blink, look: 0 }; J[`majorS_${i}`] = { who: "major", arms: "wave", blink, look: 0.5 }; J[`gunner_${i}`] = { who: "soldier", skin: "#f3c79f", blink, look: 0.5 }; J[`gunnerJ_${i}`] = { who: "soldier", skin: "#f3c79f", blink, shock: true, mouth: "o" };
  J[`soldierH_${i}`] = { who: "soldier", mouth: "smile", blink, look: 0 }; J[`gunnerH_${i}`] = { who: "soldier", skin: "#f3c79f", mouth: "smile", blink, look: 0 }; J[`emuH_${i}`] = { who: "emu", hat: true, blink, look: 0 }; });
J.emu_shock = { who: "emu", shock: true, look: 0 }; J.kangaroo = { who: "kangaroo" }; J.shield = { who: "shield" };
const b = await chromium.launch(), pg = await b.newPage(); await pg.setContent(`<body><script>${r.outputFiles[0].text}</script></body>`); await pg.waitForFunction("window.done");
for (const n in J) fs.writeFileSync(`${process.argv[2]}/${n}.png`, Buffer.from((await pg.evaluate((q) => window.pose(q), J[n])).split(",")[1], "base64"));
await b.close(); console.log(Object.keys(J).length, "poses");
