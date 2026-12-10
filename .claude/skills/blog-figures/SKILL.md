---
name: blog-figures
description: Plan, draw, wire in and check the hero image, diagrams and link-preview card for a blog post or page - figures drawn in code (Python and Pillow) from a site theme, with a phone-shaped variant per figure, claim titles, real numbers and colour by meaning. Load when a post needs images, diagrams, a hero or a figure redrawn, and whenever a page is added or retitled (every page needs a preview card).
---

# Blog figures

## Preview card: every page has one

Every page carries a link-preview card, the image Facebook, Messenger, Slack, X and iMessage show
when someone shares the link. Without one, apps crop whatever image they find on the page.

- **A new post or page:** after writing it, run `uv run --with pillow python brand/og.py` from the
  repo root (a throwaway environment, as for figures), then `make manifest`. It draws
  `assets/og/<slug>.jpg` (1200x630: the mark, a kicker, the page's `<title>` without
  ` · urzuahq`, the five-colour band) and writes the `og:` and `twitter:` tags after the page's
  description meta, from its `<title>` and description. Re-running it replaces the tags, so run it
  again whenever a title or description changes.
- **Blog posts** get their own card. Any other hand-written page gets the site fallback
  (`assets/og/site.jpg`, the org line) unless `brand/og.py` names it in `PAGES`. The generated docs
  pages share `assets/og/docs.jpg`, linked from the template in `scripts/docs.py`.
- **Write a `<meta name="description">` for every page**: it becomes the preview's text.
- `make ci` fails a page without exactly one `og:image`, `twitter:image`, `og:title` and
  `twitter:card`, or whose card is not a deployed `.jpg` or `.png` under `https://urzuahq.github.io/`.
- Facebook caches a preview: after changing one, re-scrape the URL in Facebook's Sharing Debugger.

## Figures

Every figure is drawn in code, never with an image model. Code keeps the look exact across a whole
site, lets you redraw a figure when a fact changes, and makes a phone version from the same
content. A post gets one hero and, on average, four diagrams.

Fill in once per site (the adopting repo keeps these in `scripts/theme.json` and this list):

| Placeholder | What it is |
| --- | --- |
| `<FIGURE_DIR>` | Where a post's images live, served at `/blog/<slug>/` (for example `public/blog/<slug>/`) |
| `<FONTS_DIR>` | The site's font files (a serif or display face, a sans, a mono) |
| `<THEME>` | `scripts/theme.json`: ground, ink, muted, rule, box, accent, hero ground, and the brand colours (`fruit`) |
| `<POST_DIR>` | Where post sources live (Markdown or HTML) |
| `<TEST_COMMAND>` | The narrowest check that a post and its images resolve |
| `<PREVIEW>` | How to run the site locally and expose it for review |

### This site (urzuahq.github.io)

| Placeholder | Here |
| --- | --- |
| `<FIGURE_DIR>` | `blog/<slug>/`, next to the post's `index.html` |
| `<FONTS_DIR>` | `.claude/skills/blog-figures/fonts/`: JetBrains Mono (SIL OFL, `OFL.txt` beside it), the site's only face, used for every role |
| `<THEME>` | `.claude/skills/blog-figures/scripts/theme.json`: the light palette from `assets/site.css`; text and accent words in ink; the five fruit colours (`--gooseberry`, `--yuzu`, `--kumquat`, `--bilberry`, `--pomegranate`) with their text-safe variants |
| `<POST_DIR>` | `blog/<slug>/index.html`, hand-written HTML |
| `<TEST_COMMAND>` | `make ci`, with html5lib on `PATH` (see `README.md`); it fails on a missing image path, a root-absolute URL or an image `make manifest` has not listed, and (once #57 merges) a `.jpg` or `.png` whose bytes are not that format. Use `.jpg`, not `.jpeg` |
| `<PREVIEW>` | `python3 -m http.server 8000` from the repo root, then open `http://localhost:8000/blog/<slug>/` at desktop and at 390px wide |

JetBrains Mono is wider than a proportional sans, so cards need about 15% more width or fewer words than the examples; treat every "text overflows its box" warning as a failure.

Pillow is not in the site's pinned requirements: run the scripts from a throwaway virtual environment outside the repo.

`make ci` fails a root-absolute URL, and the Content-Security-Policy blocks inline styles, so a figure in a post is written with relative paths and the site's `figure.shot` class. `.jpg` and `.png` files are published only when `scripts/check.sh` admits them (PR #57) and `make manifest` lists them:

```html
<figure class="shot">
<picture>
<source media="(max-width: 640px)" srcset="<name>.mobile.jpg">
<img src="<name>.jpg" width="1600" height="1000" alt="..." loading="lazy" decoding="async">
</picture>
</figure>
```

Keep each post's drawing functions in `brand/figures/<slug>.py` (`blog/` is published whole, `brand/` is not), importing `figure.py` from the skill, and write the images into `blog/<slug>/`.

## 1. Decide which figures the post needs

Read the finished draft first; pictures follow the argument, not the other way round.

- **One early figure explains the mechanism** the post argues for: how the thing works, in the
  reader's terms.
- **Then one per major section**, where a picture beats a paragraph: the example, the numbers, a
  before and after, the steps a reader takes, a side-by-side comparison.
- A short news post may have three; a long guide six. Skip a figure that only restates a sentence.

For each figure, write one line before drawing:

> section · claim title (the accent word marked) · the named things it draws · the data and its
> source, or "none (diagram)" · which fruit colour means what in it

If a person reviews the plan, show these lines and one rough sketch first.

## 2. The picture recipe

- **One look from hero to figure.** The theme sets ground, ink, muted ink, box fill and the brand colours.
  Never hard-code colours in a figure; read them from `<THEME>`.
- **A hero is one concrete scene** that is a physical metaphor for the post's one idea. No text, no
  UI, no faces. The index card usually shows a centred square crop, so keep the key shape inside
  the middle square.
- **A figure title is a claim, not a label**, with its key word in the italic accent: "Builds finish in
  *half the time*", not "Build times". The title states the finding.
- **Draw the real named things** as cards (the people, services and files the post
  names), not abstract boxes. A small glyph in a card can carry its meaning.
- **Use real numbers, to scale.** A figure of real data ends with a mono source line saying where
  and when it was read. A diagram that is not data has no source line and no "Illustrative" label:
  it adds nothing a reader needs.
- **Three type roles:** the display face for the title and card names, the sans for card text, a
  small uppercase mono for labels, axes and the source line.
- **Colour by meaning, in combination.** Text, titles and arrows are ink; the title's key words are
  italic ink. Colour comes from the brand's fruit colours, never one colour everywhere: give each
  kind of thing its colour (on this site green, yellow and orange mean fast, middle and slow, as
  the System 0, 1 and 2 tags do) and use the same colour for the same meaning across a post. Colour
  goes in card bands (`card(..., fruit_name=)`), bars and dots; coloured text only in the darker
  text variant (`fruit(name, text=True)`). Yellow is never text on white without its variant.
- **Comparisons sit side by side**, with matching parts in the same order.
- **Arrows run one way and never cross.** Labels wrap inside fixed boxes; nothing touches an edge.
- **Every fact in a figure is in the post's text.** A figure never introduces a claim the body
  does not make, and its alt text says only what the figure shows.

## 3. Build them

`scripts/figure.py` is a small canvas (`C`) over Pillow with the helpers every figure uses:
`title(text, accent=)`, `card(x, y, w, h, name, rows)`, `label(...)`, `arrow(points)`,
`source(text)`, `wrap(...)` and `save(path)`. It reads `<THEME>` and `<FONTS_DIR>`.
`scripts/example_figures.py` shows a flow and a comparison, each in a wide and a phone layout.

- **Draw at 2x and scale down** (`resize(..., LANCZOS)`): clean edges and crisp type.
- **Sizes:** wide figures 1600x1000 (or a taller 1600x1400 for dense ones); phone variants
  1080x1350 (4:5); heroes 2400x1050.
- **Save as JPEG at quality 85** for figures with texture or grain (a few hundred KB each); PNG only
  for flat, small images. Keep each under about 500 KB.
- **One function per figure**, kept in the repo next to the others, so anyone can redraw it when a
  fact changes. The wide and phone functions share their content (text, numbers) so the two cannot
  drift.
- Run scripts with an isolated interpreter (`python3 -I`). If the machine has no Pillow, make a
  throwaway virtual environment outside the repo and delete it after.

### Phone versions

A wide figure shown on a 390px phone is about 0.22 screen pixels per image pixel, so its text gets
small. Give every inline figure a phone-shaped sibling, `<name>.mobile.<ext>` next to `<name>.<ext>`,
drawn for the phone rather than shrunk:

- stack side-by-side cards vertically, run flows top to bottom, wrap the title onto two or three
  lines;
- keep every fact the wide version shows;
- at 1080px wide: title about 84px, body 40 to 42px, mono labels at least 33px.

The page then serves the phone file on narrow screens and the wide one elsewhere, with a
`<picture>` element (on this site, use the relative-path markup in "This site" above):

```html
<picture>
  <source media="(max-width: 640px)" srcset="/blog/<slug>/<name>.mobile.jpg">
  <img src="/blog/<slug>/<name>.jpg" alt="..." loading="lazy" decoding="async">
</picture>
```

If the site renders Markdown, do this in the image renderer: when `<name>.mobile.<ext>` exists next
to the image, wrap it in `<picture>`; otherwise render the plain image fitted to the column width,
with tap to open full size. Then a post never needs to change to gain a phone version.

### Light and dark

Pick one: either each figure is drawn on its own ground (a paper or tinted card that reads on both
a light and a dark page; simplest, and what the examples do), or you draw two variants and switch
with `<source media="(prefers-color-scheme: dark)">`. Two variants double the drawing; only do it
when the site's dark page makes the light figure glare.

## 4. Readable on a phone

Minimums at publish size, wide figure (1600px shown about 358px wide on a phone):

- headline 68px or more; labels and body text 48px or more; mono captions and numbers 33px or
  more (44px where they serve as labels);
- small print that cannot meet this moves into the post text, or the figure becomes the taller
  variant, or splits in two.

`C.save` warns on stderr when text falls below the minimum for the canvas size.

## 5. Wire them into the post

- Inline as `![alt](/blog/<slug>/<name>.jpg)` (or the site's figure markup). The phone variant needs
  no markup if the renderer picks it up.
- **Alt text describes what the figure shows**, step by step for a flow ("A change is pushed.
  Checks run on it. A reviewer approves it and it merges."). Not "diagram of X".
- Place each figure right after the paragraph that sets it up, never before its explanation.
- The hero goes in the post's front matter or header, with its own alt text.

## 6. Check them

1. Open every PNG or JPEG you made and look at it, wide and phone, before the pull request and
   after every re-render: reading the script is not looking at the figure. Text inside its frame,
   nothing overlapping or cut off, the source line clear of the text above it, arrows not crossing,
   each colour meaning the same thing everywhere it appears.
2. Run `python3 -I scripts/check_figures.py` (CI runs it through `scripts/check.sh`). It draws every
   figure without writing it and fails on text that leaves its canvas, overlaps other text, sits
   under 4px from the line above or below, or comes within 24px of the source line. It can't see
   bars, arrows or meaning, so it does not replace step 1.
3. Open each phone variant at its real size and read every label without zooming.
4. For the hero, crop the centre square and check the key shape is inside it.
5. Run `scripts/check_images.py <FIGURE_DIR>/<slug>`: every inline figure has a phone sibling, the
   sizes are right, nothing is over the size budget.
6. Run `<TEST_COMMAND>` so every image path in the post resolves.
7. Look at the post on a phone-width preview (`<PREVIEW>`) and on desktop before handing it over.
   Check every preview link answers before you send it.
