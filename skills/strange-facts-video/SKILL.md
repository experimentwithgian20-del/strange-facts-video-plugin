---
name: strange-facts-video
description: Makes a finished one-minute vertical "strange but true" history cartoon (3D Blender animals, flat cartoon people, voice, music, captions) for Facebook, Reels, Shorts or TikTok, from picking a topic to sending the video. Use it whenever the user says "make another video", "make me a video", "next video", "weird fact video", "strange facts", names a strange historical event to animate, or wants to change, re-render or continue one of these films (emu war, Wojtek, Mike the chicken, parachuting beavers), even if they do not name this skill.
---

# Strange facts video

Makes one film of about 60-65 s: 1080x1920, 30 fps, about 15 scenes. The engine, characters and four example films ship with this plugin in `${CLAUDE_PLUGIN_ROOT}`.

Work in a project folder of the user's own, never in the plugin folder, which updates overwrite. If the current folder or its repo already has `scene/kit.py`, that is the project. Otherwise make it once:

```bash
mkdir strange-facts-videos && cp -r "${CLAUDE_PLUGIN_ROOT}/." strange-facts-videos/ && cd strange-facts-videos && rm -rf .git .claude-plugin skills && git init -q -b main && git add -A && git commit -qm "chore: start"
```

Paths below start at the project root.

The newest film, `beavers/` plus `scene/beavers.py`, is the template. Open it before writing anything: a new film is a copy with new contents, not new machinery.

## Talking to the user

Assume they are not technical unless they show otherwise. Use short, plain words and no code. Say how long a step takes when it is long, and say when you start and finish it. Give measured times, not guesses.

Stop for a yes at these four points, because redoing work after rendering costs hours:

1. topic (offer about 5, one line each, with your pick; skip if they named one)
2. script
3. the look: one finished sample picture
4. all scenes: one sample picture per scene

After the fourth yes, carry on to the finished video without more questions. A yes covers only the step it was given for.

## What the films must be

- Animals are detailed 3D. People are flat cartoon cards. Backgrounds and props are very detailed.
- Funny and warm. No blood. A death is told in words and never shown.
- True story. Search the web for every claim, and note in `SCRIPT.md` what is solid, what is weak and what not to use. Soften weak claims ("probably"). Tell the user which details are invented for fun.
- Original story, characters, music and pictures. A reference video gives style only. No real brand logos or badges.

## Steps

Pick a short film name, called `<film>` below.

### 1. Computer setup

```bash
./setup.sh
pip install kokoro-onnx soundfile faster-whisper
```

### 2. Script

Write `<film>/SCRIPT.md` in the shape of `beavers/SCRIPT.md`: notes on top, then numbered lines. Only lines starting with `1.`, `2.` and so on are spoken. Aim for 150-200 words, with a hook in line 1 that says the strange thing at once, short sentences, and a last line that lands a joke or a warm ending.

### 3. Voice and word times

```bash
mkdir -p <film>/voice && cp beavers/voice/*.py <film>/voice/ && cd <film>/voice
for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -fsSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
python3 make_voice.py && python3 words.py
```

`make_voice.py` holds a spelling fix for a hard name (`Heter` to `Heeter`); replace it with one for this film. You cannot hear the result, so ask the user to check difficult names. `lines.json` then gives the start and end of every line, and scene boundaries come from it: frame = seconds x 30.

### 4. Look sample

- New animal: model it on `scene/beaver.py`. New sets: `scene/<film>_sets.py`, after `scene/beaver_sets.py`. Shared helpers are in `scene/kit.py` and `scene/dress.py`.
- New flat person: add their looks and poses to a copy of `design/tools/mike_poses.mjs` (it also holds Elmo; the drawing itself is in `options.ts`), then run `node design/tools/<film>_poses.mjs scene/cards <name>`. `person(...)` in `scene/beavers.py` shows how a card is used.
- Render one full-quality picture (width 720, 8 samples), look at it yourself, fix it, then send it.

### 5. All scenes

Copy `scene/beavers.py` to `scene/<film>.py` and replace `SHOTS` and each `if name == ...` block. Run it from `scene/`:

```bash
../.venv/bin/python -W ignore <film>.py <shot> <outdir> <width> <samples> [frame | first last step | f,f,f]
```

"CUEW initialization failed" is harmless. Existing frames are skipped, so delete old test pictures after a change. Small previews can run up to 4 at once; full-quality renders only one per computer.

Look at several moments of every scene (`full/sheet.py` makes a contact sheet), not just one, since most mistakes are in the movement. Mistakes seen before:

- a head turned away from the camera
- copies made after movement was added, which then share one movement: clone first, animate after
- something passing through a solid thing, or covering a face
- sky or empty space showing past the edge of a set when the camera moves
- sunset scenes too dark

Send the labelled sample sheets (`<film>/sheets.py`) and wait for the yes.

### 6. Render

A film takes roughly 12 hours of one 4-core computer without a graphics card. Time one frame of each scene first and tell the user the real estimate.

**One computer:** `FILM=<film> ./render.sh scene/out/<film> <shot> <shot> ...` with every shot. It can be stopped and started again.

**Several cloud computers:** only if the session has a tool that starts other sessions (`create_session`), the project is pushed to the user's own GitHub repo, and the user agrees, since each one uses their plan. With 5 computers (this one and 4 helpers) it took about 2.5 hours:

1. Time one frame of each scene, then split the scenes in `<film>/render_part.sh` (copy of the beavers one) so all five parts take equal seconds, not equal frame counts. Update the film name, jobs and frame totals.
2. Commit and push to `main`, so that the helpers get it.
3. Create 4 sessions with `create_session`: `source_url` the user's repo, `outcome_branch` `render/<film>-<n>`. The prompt: run `<film>/render_part.sh <n>` in the background, change nothing else, run it again if it stops, and report the final `PART n DONE` line.
4. Run part 1 here. A background command is stopped after 2 hours at most; run the script again and it carries on.

Frames are pushed every 10 minutes. Check them as they arrive, and re-render only the bad ones. If one part falls behind, give its remaining frames to a computer that is done.

### 7. Sound, captions, final file

Copy `mix.py`, `build.py`, `finish.sh` and `assets/` (not `shot.mp4` or `mix.wav`) from `beavers/`, and add the film's generated files to `.gitignore` as the other films do. Replace what belongs to the old film: frame count, cut times, effects and music cues, coloured words, labels, caption exceptions, branch names, and the `beavers` paths and file names. Then:

```bash
<film>/finish.sh
```

It collects all frames, runs `full/check.py`, and makes the film. Work with frames missing is refused.

### 8. Check, then send

- `full/check.py` must show nothing missing, bad or repeated. "Glitches" are fine only at camera shakes put there on purpose.
- `full/jump.py <frames dir> <cuts>` finds things that teleport.
- Look at about 48 pictures from the finished film: no caption covers a face or a number, and none is cut off.
- Loudness about -14 LUFS, peak below -1 dBFS (`ffmpeg ... ebur128=peak=true`).
- Transcribe the finished sound with faster-whisper and compare it with `words.json`. This shows that the voice can be understood over the music. Pass the audio as an array, as `words.py` does.

Make the file to send, keeping it small enough for chat:

```bash
ffmpeg -i <film>.mp4 -c:v libx264 -preset fast -b:v 5500k -maxrate 8M -bufsize 12M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart <film>_send.mp4
```

Send it in the chat with `SendUserFile`. Then archive any helper sessions, commit and push. Say what you could not check (you cannot hear it) and which details are invented.

Posting to Facebook is a separate step: do it only when the user asks for it.
