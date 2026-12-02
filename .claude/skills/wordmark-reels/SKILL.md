---
name: wordmark-reels
description: Concept, design and script short-form (TikTok/Reels) videos of "smart wordmark" logos — a word whose letters are edited so the word itself shows what it means (BOXING with a punching bag for the I, foot with toes on the f). Covers English AND Arabic (عربي) words and names. Use when the user wants logo ideas in this style, wants to turn a word or name into a wordmark concept, wants a reel/TikTok script or shot list for one, or uploads new reference videos to add to the pattern library.
---

# Wordmark Reels (English + Arabic)

The user runs a TikTok channel showing smart, minimal wordmark logos in English and Arabic.
This skill holds what has been learned from reference reels, so each session starts from it
instead of from nothing.

## Files

- `references/pattern-library.md` — the 12 tricks, with every reference example sorted by trick. **Read first.**
- `references/arabic-adaptation.md` — which tricks carry over to Arabic letters, which break, and seed concepts.
- `references/reel-format.md` — how the reference videos are built (timing, screen, end card) and the bilingual formats for this channel.
- `references/ingest-log.md` — which reference videos have been studied. Add a row for each new video you study.
- `scripts/extract_frames.sh` — turns a video into a frame grid (contact sheet) you can view with the Read tool.
- `scripts/glyphs.py`, `compose.py`, `mock.py` — Arabic mockup generator. It shapes the word with HarfBuzz using the bundled Cairo font (`assets/`, OFL licence), so joins and letter forms are real. Every glyph is split into contours (each dot is its own contour), so you can drop a dot or loop and draw a replacement in font units. `python3 mock.py sheet.html` writes the SVGs to `mockups/` plus a review sheet. Needs `pip install fonttools brotli uharfbuzz`.
- `mockups/` — mockups made so far, and the verdict on each (see the end of `arabic-adaptation.md`).

## Workflow A — user sends new reference videos

1. For each video, run `bash .claude/skills/wordmark-reels/scripts/extract_frames.sh <video> <outdir>`.
   Use the scratchpad for `<outdir>`. Then Read every `*.jpg` it writes.
2. For each logo in the video, write down: word, script, which letter was changed, what it became, and the trick number from the pattern library.
3. Before adding an example, check whether it is already in `pattern-library.md` (the reference account reposts the same logos). Only add new ones. If an example fits none of the 12 tricks, add a new trick and say so.
4. Add a row to `ingest-log.md`. Tell the user what was new and what was a repeat. Don't pad it.

## Workflow B — user gives a word or name

1. Write out the word's meaning and 5–10 objects, actions or feelings tied to it.
2. Look at every letter (in Arabic, look at the actual joined form the letter takes in this word, and at its dots) and ask: *which object already looks like this shape?* The best ideas change **one** letter, or move one part of a letter.
3. Write at least 6 ideas, each using a different trick, then pick the best 2–3. Judge every idea with the test below and say plainly which ones fail.
4. Show the winners as SVG mockups (for Arabic, use `scripts/mock.py`; always include a small-size preview and the unedited word as a control). Set the word in a real font (via `<text>` or a converted path), then draw only the changed letter as a custom path. Keep it black on white, adding at most one accent colour. That matches the reference style.
5. If the user asks for video, write the shot list using `reel-format.md`.

## The test (apply to every idea, including your own)

An idea fails if any of these is "no":
1. **Readable in one second.** Someone who has never seen it still reads the word.
2. **One edit.** The joke sits in one letter or one gap. Several drawn objects make it an illustration, not a wordmark.
3. **The object comes from the letter's shape.** The bag in BOXING works because I is already a tall thin rectangle. An object pasted where it doesn't fit is weak.
4. **Small and one-colour.** It must still work as a 32px black icon.
5. **Arabic only:** the letter joins, the letter's form for its position, and the dots that tell it apart from other letters all still read correctly. Check `arabic-adaptation.md`.
6. **Not a copy.** Don't use a word the reference account has already done with the same trick (check the pattern library). This channel needs its own ideas. Doing the Arabic version of one of their English words is allowed, but say so openly.

## Ground rules

- Be honest about quality. Most first ideas are weak. Say which ones and why.
- Never invent Arabic letter forms. If you are unsure how a letter joins in a given position, say so and pick a different letter.
- Personal names: ask whether the name belongs to a real client. For a stranger's name, don't present it as their brand.
