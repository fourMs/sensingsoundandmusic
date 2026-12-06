# How the apps look

The apps are pages of the book and should read as such. The book is built with the stock MyST
book-theme (see `myst.yml`), so the theme sets the interface: its fonts, greys, blue links and
controls, its dropdowns and tables. The book's figures are matplotlib with the default colour
cycle, so the same cycle colours every plot and canvas in the apps, and an app's plot looks like the
figure next to it in the chapter.

The values below are copied from the theme's built stylesheet (`_build/html/_assets/root-*.css`,
the `--myst-color-*` properties under `:root` and `.dark`). The theme switches to dark with a
`.dark` class; the apps are standalone pages, often opened from a link or in an iframe, and follow
`prefers-color-scheme` instead. Each app keeps these rules inline in its own `index.html`, so that
every page stays a single offline file.

## Tokens

```css
:root {
  --bg: #ffffff; --panel: #f9fafb; --surface: #f3f4f6; --canvas: #ffffff;
  --fg: #111827; --prose: #44403c; --muted: #6b7280;
  --border: #e5e7eb; --border-strong: #d1d5db;
  --accent: #2563eb; --accent-fg: #ffffff; --accent-bg: #eff6ff; --focus: #3b82f6;
  --link: #1d4ed8; --link-hover: #3b82f6; --link-underline: #60a5fa; --code: #be185d;
  --danger: #dc2626;
  --c0: #1f77b4; --c1: #ff7f0e; --c2: #2ca02c; --c3: #d62728; --c4: #9467bd;
  --c1-text: #b2590a;
  --font: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
  color-scheme: light dark;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #1c1917; --panel: #292524; --surface: #1e293b; --canvas: #1c1917;
    --fg: #ffffff; --prose: #d6d3d1; --muted: #d1d5db;
    --border: #4b5563; --border-strong: #6b7280;
    --accent: #60a5fa; --accent-fg: #1c1917; --accent-bg: #3b82f633; --focus: #60a5fa;
    --link: #60a5fa; --link-hover: #93c5fd; --link-underline: #3b82f6; --code: #f472b6;
    --danger: #f87171; --c1-text: #ff7f0e;
  }
}
```

| token | theme property | used for |
|---|---|---|
| `--bg`, `--panel`, `--surface` | `bg`, `bg-secondary`, `surface` | page, panels, dropdown headers |
| `--fg` | `text` | headings, legends, labels, buttons, text on a canvas |
| `--prose` | `prose-body` | running text |
| `--muted` | `text-tertiary` | values beside a label, hints, axis labels |
| `--border`, `--border-strong` | `border`, `border-strong` | panels and figures; buttons, selects and table heads |
| `--accent`, `--accent-bg` | `active`, `active-surface` (dark: `active-bg`) | the main action, a selected toggle, sliders |
| `--focus` | `focus-ring` | focus outlines |
| `--link`, `--link-hover`, `--link-underline` | the same names | links |
| `--code` | `code` | inline code |
| `--danger` | `danger` (dark: `danger-text`) | errors |

The accent is the theme's active blue rather than its primary `#3b82f6`, because white text on
`#3b82f6` reaches only 3.7:1. A warning in text uses `#b45309` light and `#fbbf24` dark, and a
success `#15803d` and `#4ade80`, one step darker in light mode than the theme's own warning and
success colours, for the same reason.

Contrast, measured with the WCAG formula: `--fg` on `--bg` 17.7:1 light and 17.5:1 dark; `--prose`
10.3:1 and 11.7:1; `--muted` on `--panel` 4.6:1 and 10.3:1; `--accent-fg` on `--accent` 5.2:1 and
6.9:1; `--accent` on `--accent-bg` 4.7:1 light; `--link` 6.7:1 and 6.9:1; `--danger` 4.8:1 and 6.3:1.

## Data colours

Plots and canvases use matplotlib's default cycle (`tab10`), in its order, as the book's figures do:

| token | colour | role |
|---|---|---|
| `--c0` | `#1f77b4` blue | first series, the only series |
| `--c1` | `#ff7f0e` orange | second series, "now", the tonic, the bass |
| `--c2` | `#2ca02c` green | third series |
| `--c3` | `#d62728` red | fourth series, a playhead |
| `--c4` | `#9467bd` purple | fifth series |

- A line drawn against the others, such as the sum of two tones, is `--fg`, as matplotlib draws it
  in black.
- Grid lines are `#e5e7eb` light and `#44403c` dark; secondary marks (unaccented pulses, raw data)
  `#9ca3af` and `#6b7280`; a tint behind a selection `#dbeafe` and `#1e293b`. The later colours of
  the cycle (`#8c564b`, `#e377c2`, `#7f7f7f`, `#bcbd22`, `#17becf`) follow when an app needs them.
- The same colours serve both modes. Against the dark canvas every one of the first five reaches at
  least 3:1 (blue 3.6:1, red 3.5:1), so none is lightened; an app lightens a colour for dark mode
  only if a check shows it below 3:1.
- Orange is too light for text on white (2.5:1). Text in orange uses `--c1-text`, `#b2590a` in
  light mode (4.9:1) and the cycle orange in dark mode.
- Canvas code reads its colours from the CSS variables, or from a light and a dark table that holds
  the same values.
- Drawings on top of a camera or video picture keep their bright colours, since they sit on the
  picture and not on the page, but follow the same order of hues as the plots beside them. Colours
  that are the subject of an app (the named stimuli in the eye tracker, the colour maps of a
  spectrogram or a self-similarity matrix) keep their own values.
- Text in an app that names a colour ("the tonic in orange") must still be true.

## Type and spacing

- `--font` at 16 px for the interface; running text (`p.intro`, the closing section) at line height
  1.75 and at most 65 characters wide, as in the book; controls at line height 1.5.
- One `h1` in sentence case, 1.875 rem, weight 800, in `--fg`, then the intro paragraph. Headings
  inside the closing section are 1.125 rem, weight 600.
- `legend` and `label` in weight 600 and `--fg`; values next to them in `--muted` and normal weight.
- `--mono` for code, numbers in meters and anything tabular in a fixed width; inline code in
  `--code`.
- Spacing in steps of 4 px: 4, 8, 12, 16.

## Controls, panels and figures

- Panels are `fieldset`s: 1 px `--border`, 6 px corners (the theme's `rounded-md`), `--panel`
  background, a legend in sentence case. No shadows, no gradients, no translucency.
- Buttons: `--bg` with a 1 px `--border-strong` and 6 px corners. The one main action per app (Start
  audio, Start camera) is `.primary`, filled with `--accent` and lettered in `--accent-fg`. A
  selected toggle (`aria-pressed="true"`) has an `--accent-bg` fill, an `--accent` border and
  `--accent` text, as the theme marks the active page.
- Sliders and checkboxes use `accent-color: var(--accent)`; selects match the buttons.
- Focus outlines stay: `:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }`.
- Links are `--link`, weight 500, underlined in `--link-underline`, both turning `--link-hover` on
  hover.
- Canvases and videos are the figures: full width, `--canvas` background, 1 px `--border`, 6 px
  corners, nothing drawn round them.
- Tables follow the book: no cell boxes, a 1 px `--border` under each row and `--border-strong` under
  the head, head cells in `--fg` and weight 600.
- Status is said in words, in `--muted`, or in `--danger` for an error. No glowing dots, pills or
  badges.
- The "More about this app" `details` closes the page as a MyST dropdown: 6 px corners, the
  theme's small shadow (`0 1px 3px 0 #0000001a, 0 1px 2px -1px #0000001a`), `--panel` body, a
  summary on `--surface` at 1.125 rem and weight 500, and 12 px of inner margin.
- At 390 px wide nothing scrolls sideways: wide tables sit in a wrapper with `overflow-x: auto`, and
  rows of controls wrap.

## Not used

Dark-first pages, radial or linear gradients, glows and coloured shadows, shadows other than the
dropdown's, glass panels with `backdrop-filter`, uppercase "eyebrow" labels, letter-spacing,
pill-shaped badges, colours from outside the theme and the matplotlib cycle, web fonts and shared
stylesheets.
