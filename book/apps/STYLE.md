# How the apps look

The apps should look like the rest of Alexander's material, not like a generic web app. Two sources
set the style: his website arj.no, which is Hugo with the stock PaperMod theme (neutral greys, white
page, system fonts, 8 px corners, no accent colour, no decoration), and the book's cover, a photograph
of a mirrored tunnel in violet, magenta, blue and amber with plain black-and-white type. The interface
is the website; the colour comes from the cover, and only where it carries meaning.

Each app keeps this inline in its own `index.html`, so that every page stays a single offline file.

## Palette

Light is the default, because the book is light. The greys are PaperMod's own values; the colours are
the cover's violet, amber and magenta, darkened for light and lightened for dark until text in them
reaches at least 4.5:1 on the page and on a panel.

```css
:root {
  --bg: #ffffff; --fg: #1e1e1e; --muted: #6c6c6c; --panel: #f5f5f5;
  --border: #d6d6d6; --accent: #6a3d9a; --accent-fg: #ffffff; --canvas: #ffffff;
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell,
    "Open Sans", "Helvetica Neue", sans-serif;
  color-scheme: light dark;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #1d1e20; --fg: #dadadb; --muted: #9b9c9d; --panel: #2e2e33;
    --border: #414244; --accent: #b49cf0; --accent-fg: #1d1e20; --canvas: #18191b;
  }
}
```

Data colours, in this order when an app needs more than one:

| role | light | dark |
|---|---|---|
| first series, selected, accent | `#6a3d9a` violet | `#b49cf0` |
| second series, "now", the tonic, the bass | `#a65800` orange | `#f0a24a` |
| third series | `#a3127a` magenta | `#ef7ac8` |
| grid lines | `#e6e6e6` | `#333436` |
| secondary marks (unaccented pulses, raw data) | `#b5b5b5` | `#6e6e70` |
| light tint behind a selection | `#e4dcef` | `#3d3352` |

Violet and orange stay apart for the common colour-vision deficiencies; magenta is told from violet by
lightness as well as hue. Red, green and yellow keep their meaning where an app uses them (errors,
a correct answer, a playhead, named stimuli in the eye tracker), and drawings on top of a camera or
video picture keep their bright colours, since they sit on the picture and not on the page. Text in an
app that names a colour ("the tonic in orange") must still be true.

Contrast measured with the WCAG formula: `--fg` on `--bg` 16.7:1 light and 11.9:1 dark; `--muted` 5.3:1
and 6.1:1; `--accent` as text 7.6:1 and 7.1:1, and white or dark text on an accent button the same;
orange 5.2:1 and 7.9:1; magenta 7.2:1 and 6.6:1.

## Type and spacing

- The PaperMod system font stack in `--font`, 16 px, line height 1.45; the page is narrower than
  960 px and has 16 px of padding.
- One `h1` in sentence case, 1.4 rem, then the intro paragraph. No label above the title, no
  uppercase, no letter-spacing.
- `legend` and `label` in weight 600; values next to them in `--muted` and normal weight.
- Spacing in steps of 4 px: 4, 8, 12, 16.

## Controls, panels and figures

- Panels are `fieldset`s: 1 px `--border`, 8 px corners, `--panel` background, a legend in sentence
  case. No shadows, no gradients, no translucency.
- Buttons: `--bg` with a 1 px `--border` and 6 px corners. The one main action per app (Start audio,
  Start camera) is `.primary`, filled with `--accent`. A selected toggle uses the accent too.
- Sliders use `accent-color: var(--accent)`; selects match the buttons.
- Focus outlines stay: `:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }`.
- Canvases and videos are the figures: full width, `--canvas` background, 1 px `--border`, 6 px
  corners, nothing drawn round them. Canvas code reads its colours from the CSS variables or from a
  light and a dark table that mirrors them.
- Status is said in words. No glowing dots, pills or badges.
- The "More about this app" `details` closes the page in `--muted`.

## Not used

Dark-first pages, radial or linear gradients, glows and coloured shadows, glass panels with
`backdrop-filter`, uppercase "eyebrow" labels, pill-shaped badges, teal and orange as a brand pair,
web fonts and shared stylesheets.
