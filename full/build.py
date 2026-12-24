# writes index.html: captions (1-3 words, voice-timed), labels in the free sky, scoreboard, white fades
import json, html
W = json.load(open('words.json')); DUR = 1690 / 30; END = '.,?!:'
HOT = {'soldiers', 'machine', 'guns', 'gun', 'birds', 'bird', 'lost', '1932', 'twenty', 'ten', 'thousand', 'emus', 'emu', 'invaded', 'flatten', 'beg', 'major', 'bullets', 'range', 'ambush', 'jams', 'chase', 'bumpy', 'anything', 'wait', 'shooting', 'splits', 'fifty', 'kilometres', 'chicken', 'faster', 'december', 'fewer', 'home', 'nobody', 'unluckily', 'winner', 'belongs'}
caps, cur = [], []
for i, w in enumerate(W):
    cur.append(w); nxt = W[i + 1] if i + 1 < len(W) else None
    if not nxt or w['w'][-1] in END or nxt['l'] != w['l'] or len(cur) == 3 or len(' '.join(x['w'] for x in cur + [nxt])) > 17 or nxt['w'].lower() == 'lost.': caps.append(cur); cur = []
assert sum(map(len, caps)) == len(W)
clips, tw = [], []
for k, c in enumerate(caps):
    s = round(c[0]['s'], 2); e = round(min(caps[k + 1][0]['s'] if k + 1 < len(caps) else DUR, c[-1]['e'] + .5), 2); txt = ' '.join(x['w'] for x in c).rstrip('.,:'); big = txt.lower() == 'lost'
    hot = any(x['w'].lower().strip(END) in HOT for x in c); txt = 'LOST.' if big else txt
    clips.append(f'<div id="c{k}" class="clip cap{" hot" * hot}{" big" * big}" data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="3"><b>{html.escape(txt)}</b></div>'); tw.append([s, int(big)])
# labels: start, end, top px, items (appear time, colour, small text, big text, count-up target or None)
LAB = [(4.12, 9.1, 250, [(4.12, 'red', '', '1932', 0), (5.7, 'org', 'EMUS', '20,000', 20000)]),
       (13.3, 16.75, 250, [(13.4, 'grn', 'MAJOR', '1', 0), (14.14, 'grn', 'SOLDIERS', '2', 0), (15.04, 'grn', 'GUNS', '2', 0), (15.92, 'org', 'BULLETS', '10,000', 10000)]),
       (18.28, 19.0, 270, [(18.3, 'red', '', 'OUT OF RANGE', 0)]), (23.5, 24.3, 215, [(23.5, 'red', '', 'JAMMED!', 0)]),
       (36.7, 38.45, 270, [(36.7, 'org', 'KM/H', '50', 50)]), (44.9, 48.8, 250, [(45.0, 'grn', 'BULLETS FIRED', '9,860', 9860), (46.55, 'org', 'BIRDS CLAIMED', '986', 986)])]
lt = []
for i, (s, e, top, items) in enumerate(LAB):
    h = ''.join(f'<div class="pill {c}" id="p{i}_{j}"><i id="v{i}_{j}">{b}</i>{f"<u>{a}</u>" if a else ""}</div>' for j, (t, c, a, b, n) in enumerate(items))
    clips.append(f'<div class="clip lab" id="l{i}" style="top:{top}px" data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="4">{h}</div>'); lt += [[f'{i}_{j}', t, n] for j, (t, c, a, b, n) in enumerate(items)]
SCORE = '<div class="score" id="{0}"><div class="side army">ARMY <div class="num">0</div></div><div class="side emus">EMUS <div class="num"><span id="{0}a">{1}</span><span id="{0}b">1</span></div></div></div>'
CUTS = [4.03, 12.7, 19.1, 24.4, 30.67, 38.53, 43.93, 52.1]
css = open('../test5/index.html').read().split('<style>')[1].split('</style>')[0].replace('#hud {', '.hud {').replace('#score {', '.score {')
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
<div id="h1" class="clip hud" data-start="0" data-duration="4.03" data-track-index="5">{SCORE.format("s1", 0)}</div>
<div id="h2" class="clip hud" style="top:250px" data-start="55.2" data-duration="{DUR - 55.2:.4f}" data-track-index="5">{SCORE.format("s2", 1).replace('<span id="s2b">1</span>', '')}</div>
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
tl.fromTo("#s1", {{ y: -430 }}, {{ y: 0, duration: .5, ease: "back.out(1.6)" }}, .15).fromTo("#s1", {{ y: 0 }}, {{ y: 138, duration: .55, ease: "power2.inOut", immediateRender: false }}, 3.05);
tl.fromTo("#s1a", {{ y: 0 }}, {{ y: 90, duration: .22, ease: "power2.in" }}, 3.56).fromTo("#s1b", {{ y: -90 }}, {{ y: 0, duration: .3, ease: "back.out(2)" }}, 3.64);
tl.fromTo("#s2", {{ scale: 0 }}, {{ scale: 1, duration: .4, ease: "back.out(2)" }}, 55.3);
window.__timelines["main"] = tl;
</script></body></html>''')
print(len(caps), 'captions; longest:', sorted((' '.join(x['w'] for x in c) for c in caps), key=len)[-4:])
