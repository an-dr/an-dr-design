# an-dr-design

A light, high-contrast look for websites, apps and anything else with a screen: white cards with thin sand outlines on an almost white page, near-black text, and the cobalt, teal and pink of agramakov.me.

## Use it

**On a website**, load the stylesheets, set Poppins with `ad-site`, and use the other `ad-` classes:

```html
<link rel="stylesheet" href="tokens/tokens.css">
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/components.css">
<body class="ad-site">
```

**In a web app**, leave out `fonts.css` and `ad-site`: it uses the system font.

**In LESS**, import `tokens/tokens.less`. **Anywhere else** (desktop, mobile, slides, print), take the values from `tokens/tokens.json` and follow [DESIGN.md](DESIGN.md).

**With an AI agent**, give it `DESIGN.md` and `tokens/tokens.json`, and ask it to finish with the checklist at the end of `DESIGN.md`.

## What is here

| Path | What it is |
| --- | --- |
| [DESIGN.md](DESIGN.md) | The rules: what each color means, layout, components, checklist |
| `tokens/tokens.json` | Every color, size and font, with its use. The only place to change them |
| `tokens/tokens.css`, `tokens/tokens.less` | Generated from it |
| `css/fonts.css`, `fonts/` | Poppins, the website font from agramakov.me |
| `css/components.css` | Card, button, input, navigation, row, tag, avatar, message |
| `examples/website.html` | A website in this design. Open it in a browser |
| `examples/app.html` | A mail app in this design, with selectable rows |

## Change a value

Edit `tokens/tokens.json`, then run this with Python 3:

```sh
python tools/build.py
```

It checks the contrast of every text and background pair first, and writes nothing if one is too weak. `python tools/build.py --check` only checks.

## Commits

Commits and pull requests never credit AI tools. After cloning, run this once so that Git rejects such messages:

```sh
git config core.hooksPath .githooks
```

## Licence

Poppins is under the SIL Open Font License, see [fonts/README.md](fonts/README.md). No licence has been chosen for the rest.
