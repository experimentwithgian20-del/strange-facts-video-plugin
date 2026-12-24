# writes index.html: captions (1-3 words, voice-timed), labels in the free sky, white fades
import json, html
W = [{'w': w['word'], 's': w['start'], 'e': w['end']} for w in json.load(open('words.json'))]; n = 0
for l, x in enumerate(json.load(open('voice/lines.json'))): # the line each word belongs to
    for _ in x['text'].split(): W[n]['l'] = l; n += 1
assert n == len(W)
DUR = 1950 / 30; END = '.,?!:…'
HOT = set('eighteen without 1945 fruita, dinner axe… gone isn’t alive mike mike, eyedropper possible scientists utah vein clot stem breathing there tour twenty-five cents life magazine growing eight 1947 arizona choke him forgot statue festival race headless guinness record legend head'.split())
caps, cur = [], []
for i, w in enumerate(W):
    cur.append(w); nxt = W[i + 1] if i + 1 < len(W) else None
    if not nxt or w['w'][-1] in END or nxt['l'] != w['l'] or len(cur) == 3 or len(' '.join(x['w'] for x in cur + [nxt])) > 17 or nxt['w'] in ('gone.', 'Mike,', 'legend.', 'brain'): caps.append(cur); cur = []
assert sum(map(len, caps)) == len(W)
clips, tw = [], []
for k, c in enumerate(caps):
    s = round(c[0]['s'], 2); e = round(min(caps[k + 1][0]['s'] if k + 1 < len(caps) else DUR, c[-1]['e'] + .5), 2); txt = ' '.join(x['w'] for x in c).rstrip('.,:'); big = txt.lower() in ('gone', 'legend')
    hot = any(x['w'].lower().strip(END) in HOT for x in c); txt = txt.upper() + '.' if big else txt
    clips.append(f'<div id="c{k}" class="clip cap{" hot" * hot}{" big" * big}" data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="3"><b>{html.escape(txt)}</b></div>'); tw.append([s, int(big)])
# labels: start, end, top px, items (appear time, colour, small text, big text, count-up target or None)
LAB = [(.95, 2.75, 250, [(1.0, 'red', 'MONTHS', '18', 18)]), (3.0, 7.0, 220, [(3.05, 'red', '', '1945', 0), (4.95, 'org', '', 'FRUITA, COLORADO', 0)]),
       (13.4, 15.0, 230, [(13.45, 'org', '', 'NEXT MORNING', 0)]), (40.8, 42.8, 230, [(40.86, 'red', 'POUNDS', '2.5', 0), (42.08, 'grn', '', 'ALMOST 8!', 0)]),
       (43.75, 47.4, 330, [(43.82, 'red', '', '1947', 0), (46.36, 'org', '', 'ARIZONA', 0)]), (59.1, 60.4, 230, [(59.36, 'grn', '', 'WORLD RECORD', 0)])]
lt = []
for i, (s, e, top, items) in enumerate(LAB):
    h = ''.join(f'<div class="pill {c}" id="p{i}_{j}"><i id="v{i}_{j}">{b}</i>{f"<u>{a}</u>" if a else ""}</div>' for j, (t, c, a, b, n) in enumerate(items))
    clips.append(f'<div class="clip lab" id="l{i}" style="top:{top}px" data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="4">{h}</div>'); lt += [[f'{i}_{j}', t, n] for j, (t, c, a, b, n) in enumerate(items)]
CUTS = [9.6, 13.2, 20.13, 21.9, 32.6, 38.97, 42.83, 50.3, 60.43]
css = open('../test5/index.html').read().split('<style>')[1].split('</style>')[0]
open('index.html', 'w').write(f'''<!doctype html>
<html><head><meta charset="utf-8"><script src="assets/gsap.min.js"></script>
<style>{css}
.lab {{ position: absolute; left: 60px; right: 60px; display: flex; flex-wrap: wrap; gap: 26px; justify-content: center }}
.pill {{ display: flex; align-items: center; gap: 18px; padding: 14px 34px 12px; border: 7px solid #241726; border-radius: 34px; color: #fff; box-shadow: 0 12px 0 rgba(36, 23, 38, .35) }}
.pill i {{ font-style: normal; font-size: 84px; font-variant-numeric: tabular-nums }} .pill u {{ text-decoration: none; font-size: 50px; color: #ffe9b0 }}
.grn {{ background: #5f8a55 }} .org {{ background: #e2632f }} .red {{ background: #c23b34 }}
#white {{ position: absolute; inset: 0; background: #fff6e6; opacity: 0 }}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.4f}" data-fps="30" data-width="1080" data-height="1920">
<video id="shot" class="clip" src="assets/shot.mp4" data-start="0" data-duration="{DUR:.4f}" data-track-index="0" muted playsinline></video>
<div id="vig" class="clip" data-start="0" data-duration="{DUR:.4f}" data-track-index="1"></div>
<div id="white" class="clip" data-start="0" data-duration="{DUR:.4f}" data-track-index="2"></div>
{chr(10).join(clips)}
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{DUR:.4f}" data-track-index="6"></audio>
</div><script>
window.__timelines = window.__timelines || {{}}; const tl = gsap.timeline({{ paused: true }});
{json.dumps(tw)}.forEach(([t, big], i) => tl.fromTo(`#c${{i}} b`, {{ scale: big ? 1.9 : .72, rotation: big ? -7 : 0 }}, {{ scale: 1, rotation: big ? -3 : 0, duration: big ? .26 : .12, ease: "back.out(2.4)" }}, t));
{json.dumps(lt)}.forEach(([id, t, n]) => {{
  tl.fromTo("#p" + id, {{ scale: 0, rotation: -6 }}, {{ scale: 1, rotation: 0, duration: .32, ease: "back.out(2.2)" }}, t);
  if (n) tl.fromTo("#v" + id, {{ textContent: 0 }}, {{ textContent: n, duration: .7, ease: "power2.out", modifiers: {{ textContent: v => Math.round(v).toLocaleString("en-US") }} }}, t);
}});
{json.dumps(CUTS)}.forEach(t => tl.fromTo("#white", {{ opacity: 0 }}, {{ opacity: .92, duration: .12, ease: "power1.in", immediateRender: false }}, t - .12).to("#white", {{ opacity: 0, duration: .22, ease: "power1.out" }}, t));
window.__timelines["main"] = tl;
</script></body></html>''')
print(len(caps), 'captions; longest:', sorted((' '.join(x['w'] for x in c) for c in caps), key=len)[-4:])
