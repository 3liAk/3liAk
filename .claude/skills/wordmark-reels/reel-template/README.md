# Reel template: "One idea. Two languages."

Makes a 9:16, 30fps, ~25s MP4 in the reference style: design canvas, cursor, blue selection box, pen-tool outline, then fill.
The first output is `../videos/one-idea-two-languages.mp4`.

Run from this folder:
1. Fonts: `npm pack @fontsource/poppins @fontsource/cairo`, untar each into `fonts/` (or set `FONT_DIR`), and match the folder names in build_data.py.
2. `pip install fonttools brotli uharfbuzz`, then `python3 build_data.py` writes `data.js` (glyph contours + embedded fonts).
3. `python3 sfx.py` writes `sfx.wav`. The clicks, pops, whoosh and chime are synthesised, so there's no music licensing to deal with. Add a trending sound inside TikTok.
4. `node frames.js full 30` renders the frames (uses the preinstalled Playwright). `node frames.js test 30 0.5,3.3` renders only those times, for quick checks.
5. `ffmpeg -framerate 30 -i full/f%04d.jpg -i sfx.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart out.mp4`

To make a new reel, edit `words` in build_data.py, then `SPECS` (what to hide, what to draw, timing) and `finale()` in reel.html.
Frames must render in order, because the cursor carries state from frame to frame.

## Reel 2: separate ideas (`reel2.html`, `build_data2.py`, `sfx2.py`) → `../videos/smart-logos-01.mp4`
Four separate words, not translations: wifi (arcs over the i-dot), ثلج (the three dots of ث become snowflakes), unlock (o becomes a padlock that opens), and the finale نقطة, where the dots are clicked in one by one.
Render it with `REEL=reel2.html node frames.js full2 30`, then use `sfx2.wav` in the ffmpeg step.
This mix of English and Arabic in one reel is the format the user wants. Each idea stands alone.
