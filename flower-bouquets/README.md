# Flower Bouquet Designs

300 generated flower bouquet designs, each saved as a scalable SVG in `svg/`.

![preview](preview.png)

## Viewing

Open `index.html` in a browser. You can search, filter by shape, flower, wrapping or palette, and click any design to see its details and download it.

## What makes each design different

Every design uses a different combination of:

| Ingredient | Options |
|---|---|
| Shape | Classic Dome, Grand Tower, Sweetheart, Golden Spiral, Pyramid, Wild Meadow, Cloud Nine, Peacock Fan, Rainbow Arch, Petite Posy, Crescent Moon, Bridal Cascade, Ikebana Line, Solitaire, Garden Wreath |
| Flowers (22) | rose, peony, sunflower, lily, protea, dahlia, chrysanthemum, ranunculus, poppy, anemone, orchid, carnation, hydrangea, tulip, calla lily, daisy, cherry blossom, cosmos, cornflower, baby's breath, lavender, craspedia |
| Wrapping | kraft cone, polka-dot sleeve, newspaper, double paper, ceramic vase (6 shapes, 4 patterns), glass vase, bud bottle, woven basket, teacup, ikebana bowl, ribbon tie, bridal handle, wreath ring |
| Palette (26) | Blush & Sage, Desert Saffron, Arabian Nights, Midnight Garden, Electric Neon, … |
| Colour mode | mixed, vertical ombre, radial ombre, rainbow sweep, monochrome |
| Greenery | leaves, eucalyptus, fern, olive, berries, wheat, grass |
| Backdrop | sun disc, arch, dots, rays, double frame, confetti, stripes, plain |

`manifest.json` lists the ingredients for every design.

## Making more

```bash
python3 generate.py        # rebuilds the 300 designs (same output every time)
python3 generate.py 600    # makes 600 instead
```

You only need Python 3; there are no other dependencies. The output is fixed by the random seed, so you get the same designs each run. Change `seed = 2026` in `generate.py` to get a completely new collection.

## Photo-realistic bouquets (`ai-prompts/`)

The SVGs above are illustrations. For images of real-looking flowers, `ai-prompts/` has 300 photo-realistic prompts to paste into an AI image generator (ChatGPT, Gemini, Midjourney, Ideogram, Leonardo, Firefly).

- `index.html`: search, filter, and copy any prompt with one tap (Standard or Midjourney format)
- `prompts.md` / `prompts.csv`: the same prompts as text or a spreadsheet
- `python3 generate_prompts.py 500`: makes more prompts

Each prompt is built from one of 46 design concepts (for example Desert Rose at Dusk, Oud & Amber, Ramadan Lantern Glow, King Protea Statement) and combined with an arrangement style, a vase or wrap, a setting, lighting and a camera setup.
