# Reel format

## How the reference reels are built (measured from 13 videos)

- **9:16, 720×1280, 30fps, ~25–26 s**, with an audio track (music).
- **4 logos per reel, about 5–6 s each**, then about 3 s of end card. (One reel had 5 shorter logos.)
- **Screen recording of a design program** (Illustrator/Figma look): white canvas, a visible cursor, blue selection boxes, the pen tool drawing a path, and size/position tooltips. The "being made live" feel *is* the content.
- **Each logo plays out the same way:**
  1. the plain word in a font (~1 s)
  2. select a letter and delete it, or move it (~1 s), which creates the "hole"
  3. draw the object with the pen tool, so the outline appears as a blue path (~2 s)
  4. fill it black (or the accent colour), and hold the finished logo (~1–2 s)
- No text on screen apart from the word. No voice-over. Cuts are hard, with no transitions.
- **End card:** grey background, "Learn these logo design tricks / LOGO MAKER / logomaker.vn/ebook", sometimes an Instagram handle. The end card sells something (an ebook). That is their business model.
- They **repost the same logos** (two of the 13 reels were the same bamboo/MOTHER/fish/Shark set). The format works without a constant flow of new ideas.

## Formats for this channel

Copying their format exactly with English words puts you in the same lane as an account that already has the audience. Your edge is Arabic plus bilingual content, so lead with it.

- **A — Arabic only:** 4 Arabic words, same build structure. Good for Gulf and Arabic-speaking reach.
- **B — Same idea, two scripts (strongest):** coffee → قهوة with the same cup appearing in both. About 6 s per pair, 3 pairs per reel. The "wait, it works in Arabic too?" moment is the hook.
- **C — Your name as a logo:** Arabic personal names (محمد، فاطمة، سلامة…). These get high engagement (comments asking "do mine"), but **each name post needs consent if it is a real person's brand**. Generic first names are fine.
- **D — Seasonal:** Ramadan (هلال، فانوس، تمر), UAE National Day (2 Dec), Eid. Plan these in advance.

## Shot list template (per logo)

```
LOGO n — <word> / <Arabic word>       trick: T#
0.0–1.0  plain word, font: <font>, centred
1.0–2.0  select <letter>; delete / move to <where>
2.0–4.0  pen tool draws <object>; blue path visible
4.0–5.5  fill <black | accent #hex>; hold
```

## Production notes

- Arabic fonts with clean geometric shapes are closest to the reference look. Check the licence for each font before using it in published content.
- Record at 1080×1920 even though the reference is 720p. TikTok compresses heavily.
- Write the idea down before recording. The pen-tool step looks smooth only when the path is pre-planned. Re-trace a finished SVG for the recording.

## Motion vocabulary (from the second look at reels #1–#3)

The strongest beats *move* letters with the tools, rather than redrawing them:
- **Rotate with the bounding-box handle**, showing an `Angle: 63.79°` readout by the cursor (killed: the i is laid flat; broken: "ken" rotated one letter at a time).
- **Drag**, showing a `dX / dY` readout.
- Pen-draw, then fill, is only one of the beats.
**Rule for this channel:** each logo should end with the letters *doing* the word (spin, escape, snap into focus, fly away), not just showing an object.
Reel 2 (`reel-template/reel3.html` → `videos/smart-logos-02.mp4`) uses this: undo (the arrow spins with an Angle readout), هروب (the dot of ب runs off screen with a dX readout, then peeks back in), focus (blurred until the o becomes a focus ring), حرية (the dots of ة become birds that fly).

## User rule: end on a still logo (2026-12-02)
The movement is only *how the logo is made*. Every scene must end with the finished logo **held still** (~1–1.7 s): no cursor, no editing tools, a slight ease-in zoom, then no motion.
The final logo must work as a static logo on its own. A motion idea is only allowed if its frozen end state still tells the story (هروب: the dot stopped just outside ب with speed lines; حرية: the birds settled where the dots were).
The reel ends with a still 2×2 grid of all the final logos, not a text card. Export each final logo with `reel-template/export_logos.js` (SVG + 3× PNG) into `logos/`.
