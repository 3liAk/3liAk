#!/usr/bin/env python3
"""Builds unique, photo-realistic bouquet prompts for AI image generators.

Each prompt starts from a hand-written design concept (flowers and colours
chosen to work together) and is combined with an arrangement style, a vessel
or wrap, a setting, lighting and a camera setup.  Output:

    prompts.md    readable list
    prompts.csv   spreadsheet / bulk upload
    prompts.js    data for index.html (copy buttons)

    python3 generate_prompts.py        # 300 prompts
    python3 generate_prompts.py 500
"""
import csv
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# name, flowers, greenery, palette, mood
CONCEPTS = [
    ("Desert Rose at Dusk", "garden roses in apricot and dusty coral, desert roses (adenium), dried palm spears, golden pampas grass", "silver-blue eucalyptus", "terracotta, sand, burnt apricot and soft gold", "warm, earthy, Arabian dusk"),
    ("Oud & Amber", "deep burgundy dahlias, amber spray roses, bronze chrysanthemums, dried date-palm fronds", "copper beech leaves", "burgundy, amber, bronze and smoky brown", "rich, opulent, fragrant"),
    ("Pearl of the Gulf", "white phalaenopsis orchids, ivory garden roses, white lisianthus, sprays of tiny white waxflower", "trailing jasmine vine", "pearl white, ivory and pale champagne", "luxurious, serene, coastal"),
    ("Saffron Souk", "orange ranunculus, saffron-yellow craspedia, marigolds, orange spray roses, dried chili sprigs", "olive branches", "saffron, marigold, cinnamon and olive green", "vibrant, spiced, festive"),
    ("Midnight Majlis", "black-purple calla lilies, deep plum anemones, black scabiosa, dark burgundy peonies", "black-tinted ruscus", "midnight purple, black, plum and a touch of gold", "moody, dramatic, nocturnal"),
    ("Blush Wedding Cloud", "blush peonies, white garden roses, pale pink sweet peas, baby's breath clouds", "silver dollar eucalyptus", "blush, cream and sage", "romantic, soft, bridal"),
    ("English Cottage Garden", "foxgloves, delphiniums, old-fashioned pink roses, sweet peas, lady's mantle, chamomile", "garden mint and wild grasses", "lilac, pink, sky blue and fresh green", "loose, nostalgic, just-picked"),
    ("Tropical Paradise", "red ginger, heliconia, bird of paradise, pink anthurium, protea", "monstera leaves and palm fronds", "fiery red, orange, hot pink and jungle green", "bold, exotic, sun-drenched"),
    ("Nordic Winter Frost", "white amaryllis, white ranunculus, frosted thistles, white hellebores, snowberry branches", "blue spruce and frosted pine", "icy white, silver and blue-green", "crisp, quiet, wintry"),
    ("Japanese Spring", "cherry blossom branches, white camellias, pale pink tulips, ranunculus", "moss and bamboo leaves", "soft pink, white and pale green", "delicate, calm, zen"),
    ("Provence Lavender Market", "fresh lavender bundles, white garden roses, chamomile daisies, purple stock", "rosemary and olive sprigs", "lavender, cream and silver green", "rustic, fragrant, sunny"),
    ("Sunflower Harvest", "giant sunflowers, rudbeckia, golden wheat ears, orange zinnias, craspedia", "oak leaves", "sunflower yellow, burnt orange and wheat gold", "cheerful, abundant, late summer"),
    ("Moody Dutch Masters", "parrot tulips, overblown garden roses, fritillaria, peonies, hellebores", "trailing ivy and blackberry branches", "deep reds, peach, aubergine and gold", "painterly, baroque, still-life"),
    ("Ocean Breeze", "blue delphiniums, white hydrangeas, blue thistle (eryngium), white sea holly", "dusty miller and sea grass", "ocean blue, white and silver", "fresh, airy, coastal"),
    ("Candy Pop", "hot pink gerberas, orange ranunculus, yellow tulips, magenta carnations, lime green chrysanthemums", "bright green aspidistra", "hot pink, tangerine, lemon and lime", "playful, joyful, pop-art"),
    ("Monochrome Elegance", "white calla lilies, white anthurium, white tulips, white orchids", "dark green aspidistra leaves, sculpturally folded", "pure white and deep green", "minimal, architectural, modern"),
    ("Autumn Woodland", "rust chrysanthemums, burnt orange roses, dried hydrangeas, rose hips, seeded eucalyptus", "maple leaves and fern", "rust, copper, mustard and moss", "cosy, forest, autumnal"),
    ("Wild Meadow", "cornflowers, poppies, cosmos, Queen Anne's lace, daisies, scabiosa", "wild grasses and oat stems", "cornflower blue, poppy red, white and green", "free, wild, untamed"),
    ("King Protea Statement", "king protea, pincushion protea, banksia, leucadendron, kangaroo paw", "silver brunia and grevillea foliage", "dusty pink, silver, olive and rust", "sculptural, South African, bold"),
    ("Peony Obsession", "coral charm peonies, Sarah Bernhardt peonies, peony buds in three stages of opening", "peony foliage", "coral, blush and soft pink", "lush, abundant, romantic"),
    ("Valentine Red", "deep red Explorer roses, red ranunculus, red anemones with black centres, red hypericum berries", "dark glossy camellia leaves", "crimson, deep red and dark green", "passionate, classic, romantic"),
    ("Pastel Easter Basket", "pastel tulips, yellow daffodils, grape hyacinth (muscari), pale pink hyacinths, white narcissus", "pussy willow branches", "butter yellow, lilac, mint and blush", "fresh, springtime, gentle"),
    ("Golden Anniversary", "golden yellow roses, champagne spray roses, gold-dusted dried ruscus, yellow orchids", "gilded magnolia leaves", "gold, champagne and ivory", "celebratory, elegant, luminous"),
    ("Dried Boho", "dried bunny tails, bleached ruscus, pampas grass, dried palm suns, preserved roses, dried limonium", "dried eucalyptus", "beige, terracotta, cream and blush", "bohemian, textured, timeless"),
    ("Ramadan Lantern Glow", "white roses, white jasmine, golden spray roses, dried date branches, white orchids", "olive leaves", "ivory, warm gold and soft green", "spiritual, warm, glowing"),
    ("Eid Celebration", "pink and white roses, purple lisianthus, white freesias, gypsophila, gold-tipped leaves", "eucalyptus and pittosporum", "pink, lilac, white and gold", "festive, generous, joyful"),
    ("Blue Hour Hydrangea", "giant blue and violet hydrangeas, blue muscari, purple clematis, lavender roses", "dark green hosta leaves", "blue, violet, periwinkle and lilac", "cool, dreamy, twilight"),
    ("Citrus Garden", "orange roses, yellow ranunculus, kumquat branches with fruit, white orange blossom, lemon slices", "lemon leaves", "orange, lemon, white and glossy green", "zesty, fresh, Mediterranean"),
    ("Ikebana Minimal", "a single branch of flowering quince, one white camellia, two stems of iris", "a curved willow branch", "white, deep violet and natural brown", "sparse, meditative, balanced"),
    ("Victorian Mourning Romance", "deep burgundy roses, black hellebores, dark purple tulips, chocolate cosmos", "dark ivy and copper leaves", "oxblood, chocolate, plum and black", "gothic, romantic, mysterious"),
    ("Sorbet Summer", "peach roses, apricot dahlias, coral zinnias, butter-yellow lisianthus, pale orange sweet peas", "light green pittosporum", "peach, apricot, coral and butter", "juicy, warm, summery"),
    ("Arctic Orchid", "white cymbidium orchids, white and green vanda orchids, white anthuriums", "clear glass branches and silver tillandsia", "white, mint green and silver", "sleek, futuristic, luxurious"),
    ("Persian Garden", "deep pink damask roses, pomegranate branches with fruit, saffron crocus, purple irises", "fig leaves and myrtle", "damask pink, pomegranate red, purple and saffron", "poetic, ancient, abundant"),
    ("Berry Bramble", "burgundy scabiosa, raspberry ranunculus, blackberry stems, purple astrantia, wine-coloured dahlias", "bramble leaves and rose hips", "raspberry, blackberry, wine and plum", "jammy, rich, late summer"),
    ("Sakura Night", "cherry blossom branches, white sweet peas, pale pink ranunculus, tiny white spirea", "spirea branches", "pale pink, white and silver", "ethereal, moonlit, Japanese"),
    ("Mint Julep", "green hydrangea, green cymbidium orchids, green chrysanthemum (yoko ono), white lisianthus", "mint leaves, bells of Ireland, green amaranthus", "green on green with white", "fresh, cool, tonal"),
    ("Royal Velvet", "purple calla lilies, deep purple anemones, violet roses, lilac sweet peas, purple lisianthus", "silver dusty miller", "royal purple, violet, lilac and silver", "regal, velvety, luxurious"),
    ("Sunrise Ombre", "roses arranged in an ombre from deep red at the base through orange and peach to pale yellow at the top", "glossy salal leaves", "red to orange to yellow gradient", "radiant, hopeful, gradient"),
    ("Tulip Mania", "fringed tulips, parrot tulips, double peony tulips, and striped Rembrandt tulips in mixed colours", "tulip foliage", "flame red, cream, purple and yellow", "historic Dutch, playful, abundant"),
    ("Coastal Driftwood", "white garden roses, blue thistle, sea lavender (limonium), dusty miller, white ranunculus", "seagrass and driftwood twigs", "sand, white, soft blue and silver", "beachy, weathered, calm"),
    ("Fire & Ice", "fiery red and orange roses next to icy white and pale blue hydrangeas, split down the middle", "silver eucalyptus", "red-orange against icy white and blue", "contrasting, dramatic, modern"),
    ("Neon Garden", "electric pink orchids, vivid orange gerberas, bright yellow billy buttons, tinted blue roses", "lime green fern", "neon pink, electric orange, lemon and electric blue", "loud, fun, high-energy"),
    ("Café au Lait", "café au lait dahlias, toffee roses, beige lisianthus, dried bunny tails", "dusty olive foliage", "coffee, latte, cream and taupe", "neutral, refined, soft"),
    ("Lily of the Valley Bridal", "lily of the valley, white sweet peas, stephanotis, white garden roses", "myrtle", "pure white and fresh green", "classic, royal-wedding, delicate"),
    ("Desert Bloom", "flowering cactus blossoms, yellow and pink succulents (echeveria), proteas, dried banksia", "air plants and dusty sage", "cactus green, coral pink, sand and lemon", "arid, sculptural, unexpected"),
    ("Hellebore Winter Rose", "plum and speckled hellebores, white anemones, burgundy ranunculus, ilex berries", "pine and cedar", "plum, cream, berry red and evergreen", "wintry, festive, rich"),
]

STYLES = [
    ("round hand-tied bouquet", "a dense, perfectly rounded hand-tied bouquet with stems spiralled"),
    ("cascading bridal bouquet", "a cascading bridal bouquet with flowers and vines trailing down in a teardrop shape"),
    ("loose garden-style bouquet", "a loose, airy, garden-style bouquet with natural movement and varied stem heights"),
    ("tall statement arrangement", "a tall, dramatic statement arrangement over one metre high"),
    ("asymmetric crescent arrangement", "an asymmetric crescent-shaped arrangement sweeping to one side"),
    ("compact posy", "a small, tight posy"),
    ("ikebana-inspired arrangement", "a minimalist ikebana-inspired arrangement with deliberate negative space"),
    ("flower box arrangement", "flower heads packed tightly in a luxury round hat box"),
    ("wild meadow armful", "an abundant armful of flowers, as if just gathered from a field"),
    ("heart-shaped arrangement", "flower heads arranged tightly into a perfect heart shape"),
    ("floating flower crown arrangement", "an arrangement shaped like a crown or wreath, flowers circling an open centre"),
    ("cloud arrangement", "a huge, cloud-like, overflowing arrangement"),
]

VESSELS = [
    "wrapped in kraft paper and tied with twine",
    "wrapped in layered translucent tissue paper with a silk ribbon",
    "wrapped in black matte florist paper with a satin bow",
    "wrapped in vintage newspaper with a jute bow",
    "in a clear glass cylinder vase with visible stems in water",
    "in a hand-thrown matte ceramic vase",
    "in an antique brass urn",
    "in a fluted crystal vase",
    "in a woven rattan basket",
    "in a vintage porcelain teapot",
    "in a white marble footed bowl",
    "in a terracotta pot with a weathered patina",
    "in a black luxury round flower box with a gold lid",
    "in a hammered copper jug",
    "in a recycled glass bottle cluster",
    "held by a bride, stems wrapped in ivory silk ribbon with pearl pins",
    "in a traditional Arabic brass dallah coffee pot",
    "wrapped in sheer organza with a long trailing velvet ribbon",
]

SETTINGS = [
    "on a rustic oak farmhouse table",
    "on a white marble countertop in a bright minimalist kitchen",
    "against a seamless pastel studio backdrop",
    "against a dark charcoal plaster wall",
    "on a sunlit windowsill with sheer linen curtains",
    "in a lush greenhouse",
    "on a stone balcony overlooking the sea",
    "on a café table on a Paris street",
    "in a luxury hotel lobby",
    "in a sand-coloured courtyard with Arabic mashrabiya screens",
    "on a vintage velvet chaise",
    "in the desert dunes at golden hour",
    "on a bed of moss in a misty forest",
    "on a wooden jetty by a still lake",
    "on a library desk beside old books",
    "on a dining table set for a candlelit dinner",
    "in a modern concrete gallery space",
    "on a picnic blanket in a wildflower field",
    "on a florist's workbench surrounded by stems and scissors",
    "in a Moroccan-tiled room with zellige tiles",
]

LIGHTING = [
    "soft natural window light",
    "warm golden-hour sunlight",
    "moody chiaroscuro lighting, like a Dutch still-life painting",
    "bright, airy high-key lighting",
    "dramatic single spotlight with deep shadows",
    "soft overcast diffused light",
    "warm candlelight glow",
    "backlit with a glowing rim of sunlight through the petals",
    "cool blue-hour twilight",
    "dappled light filtering through leaves",
]

CAMERAS = [
    "shot on a Canon EOS R5 with a 85mm f/1.4 lens, shallow depth of field",
    "shot on a Sony A7R V with a 50mm f/1.2 lens, creamy bokeh",
    "medium format Hasselblad photograph, 80mm lens, rich detail",
    "close-up detail shot, 100mm macro lens, dewdrops on the front petals",
    "overhead flat-lay composition, 35mm lens",
    "editorial magazine photograph, 70mm lens",
    "shot on Kodak Portra 400 film, soft grain",
    "low-angle hero shot, 35mm lens",
]

OUTDOOR = ("greenhouse", "balcony", "Paris street", "courtyard", "desert", "forest", "jetty", "wildflower field")


def lights_for(setting):
    if "golden hour" in setting:
        return ["warm golden-hour sunlight", "backlit with a glowing rim of sunlight through the petals"]
    outdoor = any(k in setting for k in OUTDOOR)
    ok = []
    for l in LIGHTING:
        if outdoor and ("candle" in l or "spotlight" in l or "window" in l or "high-key" in l or "chiaroscuro" in l):
            continue
        if not outdoor and "dappled" in l:
            continue
        ok.append(l)
    return ok


ADJ = ["Velvet", "Gilded", "Hidden", "Silken", "Morning", "Twilight", "Whispered", "Golden", "Secret", "Moonlit",
       "Lush", "Wild", "Tender", "Radiant", "Quiet", "Royal", "Dusky", "Sunlit", "Painted", "Enchanted"]

NEGATIVE = "illustration, cartoon, painting, 3D render, CGI, plastic or fake flowers, wilted petals, extra stems, text, watermark, logo, blurry, oversaturated"


def build(n):
    R = random.Random(2026)
    out, seen = [], set()
    i = 0
    while len(out) < n:
        concept = CONCEPTS[i % len(CONCEPTS)]
        i += 1
        style = R.choice(STYLES)
        vessel = R.choice(VESSELS)
        if style[0] == "cascading bridal bouquet":
            vessel = R.choice([VESSELS[15], VESSELS[17], VESSELS[1]])
        if style[0] == "flower box arrangement":
            vessel = VESSELS[12]
        if style[0] == "ikebana-inspired arrangement":
            vessel = R.choice([VESSELS[5], VESSELS[10], VESSELS[11]])
        setting = R.choice(SETTINGS)
        light = R.choice(lights_for(setting))
        cam = R.choice(CAMERAS)
        key = (concept[0], style[0], vessel)
        if key in seen:
            continue
        seen.add(key)
        name, flowers, greens, palette, mood = concept
        prompt = (
            f"Professional photograph of {style[1]} featuring {flowers}, with {greens}, "
            f"{vessel}, {setting}. Colour palette: {palette}. Mood: {mood}. "
            f"{light[0].upper() + light[1:]}, {cam}. Photorealistic, ultra-detailed petal texture, "
            f"fresh flowers, award-winning floral design, 8k."
        )
        title = f"{R.choice(ADJ)} {name}"
        out.append(dict(
            id=len(out) + 1, title=title, concept=name, style=style[0], vessel=vessel, setting=setting,
            lighting=light, camera=cam, prompt=prompt,
            midjourney=prompt + " --ar 4:5 --style raw --no " + NEGATIVE.replace(", ", ", "),
            negative=NEGATIVE,
        ))
    # make titles unique
    counts = {}
    for p in out:
        counts[p["title"]] = counts.get(p["title"], 0) + 1
        if counts[p["title"]] > 1:
            p["title"] += " " + ["", "", "II", "III", "IV", "V", "VI", "VII", "VIII"][min(counts[p["title"]], 8)]
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    data = build(n)
    with open(os.path.join(HERE, "prompts.js"), "w") as fh:
        fh.write("window.PROMPTS = %s;\n" % json.dumps(data, ensure_ascii=False))
    with open(os.path.join(HERE, "prompts.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "title", "concept", "style", "prompt", "midjourney_prompt", "negative_prompt"])
        for p in data:
            w.writerow([p["id"], p["title"], p["concept"], p["style"], p["prompt"], p["midjourney"], p["negative"]])
    with open(os.path.join(HERE, "prompts.md"), "w") as fh:
        fh.write("# %d Photo-Realistic Bouquet Prompts\n\n" % len(data))
        fh.write("Paste any prompt into ChatGPT, Gemini, DALL·E, Ideogram, Leonardo or Firefly. "
                 "For Midjourney, use the version in `prompts.csv` (it has `--ar 4:5 --style raw` and a `--no` list). "
                 "If your tool has a negative-prompt box, put this in it:\n\n> %s\n\n" % NEGATIVE)
        for p in data:
            fh.write("## %03d. %s\n*%s · %s*\n\n```\n%s\n```\n\n" % (p["id"], p["title"], p["concept"], p["style"], p["prompt"]))
    print("wrote %d prompts" % len(data))


if __name__ == "__main__":
    main()
