# SavEmojis Color

An open-source colour emoji font: soft 3D shapes with gradients, gentle depth and a light glass shine — the look of
[SavComponents](https://www.savcomponents.com) Glass, drawn from scratch.
Made for the Emoji add-on and [emojiaddon.com](https://www.emojiaddon.com), with the support of AI (see
[How it was made](#how-it-was-made)).

**Download:** [the latest release](https://github.com/Sav22999/savemojis-color/releases/latest) (fonts, drawings,
animated emojis) · **See them all:** [emojiaddon.com/emojis/savemojis-color](https://www.emojiaddon.com/emojis/savemojis-color/)
and [the animated ones](https://www.emojiaddon.com/emojis/savemojis-color/animated/)

**Version 2.0.1 — every emoji of Unicode (Emoji) 18.0 drawn again in 3D**, 3,972 drawings: all the fully-qualified
emojis of `data/emoji-test.txt` with every skin tone and combination, plus the components (skin tones, hair).
The flat drawings of versions 1.x are still in `svg/`.

## Files

| Path | What |
|---|---|
| `svg3d/<code points>.svg` | The drawings, 128 × 128, named by their code points without `fe0f` (`1f44d-1f3fd.svg`, `23-20e3.svg`) |
| `svg/<code points>.svg` | The flat drawings of versions 1.x (the font takes the 26 regional indicator letters from here) |
| `fonts/SavEmojisColor.ttf` | TrueType outlines — install it on Windows, macOS, Linux, Android |
| `fonts/SavEmojisColor.otf` | The same with CFF outlines, for programs that prefer OpenType-CFF |
| `fonts/SavEmojisColor.woff` (`.woff2`) | For websites |
| `preview/index.html` | Every emoji written with the font, by group (switch TTF / OTF / WOFF / SVG, change the size) |
| `tools/kit3d.py` | The shared palette, gradients and shapes; `STYLE3D.md` is the style guide |
| `tools/sets3d/<set>.py` | The drawings, one set per group of Unicode: smileys, hands, people, animals, food (and activities), travel, objects, symbols, flags |
| `tools/draw3d.py` | Writes `svg3d/` from the sets, tells what is missing, draws review sheets and galleries |
| `tools/clip3d.py` | Tells which drawings are cut by the edges of the tile |
| `tools/build-font3d.py` | Builds the fonts from `svg3d/` |
| `tools/kit.py`, `tools/sets/`, `tools/draw.py`, `tools/build-font.py` | The tools of the flat 1.x set (`STYLE.md`) |
| `archive/3d-a/` | The other 3D style that was tried, and the variants that were not chosen |
| `tools/preview.py` | Writes `preview/index.html` |
| `animated/svg/`, `animated/webp/`, `animated/gif/` | **SavEmojis Color Animated**: the emojis of the add-on's main sections, moving (see below) |
| `tools/animate3d.py` | Writes `animated/` from the drawing sets |
| `data/emoji-test.txt` | Unicode's list of emojis (Unicode License v3): the coverage and every way of writing an emoji |

```sh
python3 tools/draw3d.py                        # every set -> svg3d/ (+ coverage)
python3 tools/draw3d.py --set animals --sheet  # one set, with review sheets in preview/sheets3d/
python3 tools/clip3d.py                        # drawings cut by the edges
python3 tools/build-font3d.py --version 2.0.1  # fonts/ (pip install fonttools; brotli for WOFF2)
python3 tools/preview.py
python3 tools/animate3d.py --mark && python3 tools/animate3d.py && python3 tools/animate3d.py --export-only --jobs 7   # animated/ (Chrome, img2webp, ffmpeg)
```

When Unicode adds emojis: replace `data/emoji-test.txt`, run `draw.py --set <name> --missing` for each set, draw what is
listed, build again (`draw3d.py --set <name> --missing`).

## Where it works

Every font file carries three colour formats, and each system or browser draws at least one of them:

| Format | Read by | Emojis |
|---|---|---|
| **COLRv1** | Chrome, Edge and Chromium browsers (98+), Firefox 107+, Windows 11, Android 12+, recent Linux | all, with their gradients |
| **OpenType-SVG** | Safari and the apps of macOS and iOS, Firefox, Adobe apps | all, with their gradients |
| **COLRv0** | Older programs: Windows 10, older Android and Firefox | 2,980 in flat colours, the others as a one-colour silhouette |

COLRv1 and OpenType-SVG draw the gradients exactly as the drawings of `svg3d/`. COLRv0 knows only flat colours and can
hold at most 65,535 colour layers in a whole font: each gradient becomes one colour, the emojis without a skin tone come
first, and the last 1,018 (mostly skin-tone variants) get their silhouette in one colour.

On a website:

```css
@font-face {
    font-family: 'SavEmojis Color';
    src: url('SavEmojisColor.woff2') format('woff2'), url('SavEmojisColor.woff') format('woff'),
         url('SavEmojisColor.ttf') format('truetype');
}
.emoji { font-family: 'SavEmojis Color', 'Apple Color Emoji', 'Segoe UI Emoji', 'Noto Color Emoji', sans-serif; }
```

## SavEmojis Color Animated

**The emojis of the Emoji add-on's sections Smileys, Animals, Symbols, Food and drinks, Flags, Technologies and office,
Hands and parts of body and Other move** (the list is `tools/animated-keep.txt`: 1,393 emojis, 1,638 files with the skin
tones), in a short loop and in 3D. Many have their own choreography (😂 the tears fly, ❤️ a heartbeat, 👋 the hand
waves, 🔥 the flames flicker, 🤥 the nose grows, 🐋 the tail beats up and down, 🪩 the mirrors go round…), the others
move the way their group does: faces blink with a motion that fits their mood, hands make their gesture, animals
breathe, wag and flap, plants sway, objects ring, tick and glow, solid signs turn with their thickness and flags wave.
Skin-tone variants move like their base emoji.

They are the drawings of `svg3d/`, not drawn again: `tools/animate3d.py` draws the sets with their parts named (eyes,
mouth, tears, hands, wheels, flames, cloth…) and moves those parts with CSS animations, so the animated emoji always
matches the still one, and every loop starts on the still picture. Nothing leaves the tile; with "reduce motion"
turned on in the system they stay still.

| Path | What |
|---|---|
| `animated/svg/<code points>.svg` | Animated SVG (CSS `@keyframes`, about 10 KB each): for websites, `<img src="…">` is enough |
| `animated/webp/<code points>.webp` | Animated WebP, 128 × 128, 15 fps, transparent: for chats and stickers |
| `animated/gif/<code points>.gif` | Animated GIF, 128 × 128, 15 fps, transparent (hard edges on dark backgrounds: prefer WebP) |
| `tools/animate3d.py` | Writes `animated/` (`--mark`, then the SVG files; `--export --jobs 7` for WebP and GIF) |
| `archive/animated-1/` | The 264 animated emojis of the flat set (1.x), with `tools/animate.py` |

A font cannot move: copying an emoji still copies the character, drawn by the still font. The animated files are
pictures, to put in a page or send as images. Same licence as the drawings (CC BY 4.0).

## How it was made

SavEmojis Color and SavEmojis Color Animated are made by Saverio Morelli with the support of AI: AI tools helped write
the code that draws the emojis (`tools/sets3d/`, `tools/sets/`), builds the fonts (`tools/build-font3d.py`) and animates them
(`tools/animate3d.py`).

## Licence

Three licences, one for each kind of file (details in [LICENSING.md](LICENSING.md)):

- Fonts (`fonts/`): [SIL Open Font License 1.1](LICENSE) — free to use, embed, share and modify; the fonts cannot be sold on their own.
- Drawings (`svg3d/`, `svg/`, `animated/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — credit "SavEmojis by Saverio Morelli".
- Tools (`tools/`, `preview/`): [MPL 2.0](LICENSES/MPL-2.0.txt), like the add-on. `data/emoji-test.txt`: © Unicode, Inc.,
  [Unicode License v3](https://www.unicode.org/license.txt).

The drawings are original: every emoji was drawn from its meaning, not traced from or based on Twemoji, Noto, Apple,
OpenMoji, Fluent or any other set. National flags follow their official designs (simplified emblems).

## History

Until version 1.3.2 SavEmojis Color lived in the `savemojis/` folder of [Sav22999/emoji](https://github.com/Sav22999/emoji),
the repository of the Emoji add-on. It moved here with its whole history; the releases 1.0 to 1.3.2 are here too.
