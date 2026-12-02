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
