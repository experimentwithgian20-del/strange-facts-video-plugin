# Strange facts video

A Claude Code plugin that makes one-minute vertical cartoons about strange true history: 3D animals, flat cartoon people, voice, original music and captions.

![Scenes from the parachuting beavers film](beavers/samples_1.jpg)

## Install

In Claude Code:

```
/plugin marketplace add experimentwithgian20-del/strange-facts-video-plugin
/plugin install strange-facts-video@strange-facts
```

Then say: `make me a weird fact video`. Claude asks for your yes on the topic, script, look and scenes before the long render.

## You need

- Linux (or a Claude Code cloud session) with `uv`, Node.js, Python 3.13 and `ffmpeg`. The scripts do not run on macOS or Windows as they are.
- To draw new flat people: `playwright` with Chromium.
- About 10 GB of free disk and an internet connection for setup.
- Patience: about 12 hours of rendering on one 4-core computer, or about 2.5 hours on 5.

## What is inside

- `skills/`: the steps Claude follows.
- `scene/`: 3D sets, animals and flat character pictures. `design/`: the tool that draws the people.
- `audio/`: the music and sound instruments. `full/`: checks, and the Emu War film's captions and mix.
- `beavers/`, `mike/`, `wojtek/`: three more example films. `beavers/` is the template for new ones.

Facts in the example scripts were checked from web search results, not always from the full sources. See each `SCRIPT.md`. Code by others is credited in `THIRD_PARTY.md`.

## Licence

MIT, see `LICENSE`: use it, change it and share it, and keep the copyright notice. Parts made by others are listed in `THIRD_PARTY.md`.
