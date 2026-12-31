# Design

Values are in `tokens/tokens.json`; names in `code` below are the names there.

## The idea

1. **Panels are separate things.** Each one is a white card with its own outline, with space around it. Nothing runs into its neighbor.
2. **Text is dark.** Main text is near-black and secondary text is dark gray. Pale gray text is never used to make something look quiet.
3. **The page stays quiet, so color means something.** Backgrounds are white or almost white. Each accent has one job.
4. **Warm neutrals, cool accents.** Outlines, dividers and hover fills lean to sand, never to blue-gray. That is what makes the cobalt stand out.

## What each color means

| Color | Job | Not for |
| --- | --- | --- |
| Cobalt `cobalt` | What you can act on, titles, where you are | Large filled areas |
| Teal `teal`, `teal-tint` | The item you selected | Text: `teal` is too light to read on white |
| Pink `pink`, `pink-text` | What is new, and how many | Errors |
| `success`, `warning`, `danger` | The result of an action, with a word | Decoration |

Where you are (cobalt tint) and what you selected (teal tint) stay different, because both are often visible at once.

Tags may use any of the three tints with the matching dark text. If a tag brings its own color, such as a mail label, keep its hue on a pale tint and use `text` on it: `hsl(from currentColor h 62% 89%)`.

## Surfaces

| Surface | Fill | Outline |
| --- | --- | --- |
| Page or window | `frame` | None |
| Card, panel, sidebar | `card` | 1px `card-edge` |
| Search field on the page | `card` | 1px `card-edge` |
| Input in a form | `card` | 1px `control-edge` |
| Quiet button in a card | `soft` | None |

`frame` and `card` are almost the same white, so **the outline is what separates the panels**. Never drop it. Don't add shadows or gradients, and don't put an outlined card inside another card: divide its inside with 1px `line`.

## Layout

- **App window:** cards fill the window with `gap` (8px) between them and at the right and bottom edges. The top bar and the icon rail have no card; they sit on the page. Each card scrolls on its own.
- **Website:** a column of at most 1080px, `gap-page` (24px) between cards, 48px between sections. Titles and introductions sit on the page; grouped content sits in cards.
- **Corners:** 12px for cards, 8px for controls, 6px for tags. The smaller the thing, the smaller the corner.
- **Phone:** one column. The page never scrolls sideways.
- Running text is at most about 68 characters wide.

## Text

| Where | Font | Why |
| --- | --- | --- |
| Websites | Poppins, `font-site` | The font of agramakov.me |
| Apps and dense screens | The system font, `font-app` | Narrower, so more fits in a row, and sharp at small sizes |

Use one of them per page. Poppins comes in 400, 400 italic, 500 and 600; anything bolder shows as 600. It has no Cyrillic letters, so that text falls back to the system font.

| Text | Size | Weight | Color |
| --- | --- | --- | --- |
| Page title | 28–40px | 650 | `cobalt` |
| Section title | 22px | 650 | `cobalt` |
| Card title | 18px | 650 | `cobalt` |
| Running text | 15px, line height 1.6 | 400 | `text` |
| Controls and rows | 14px | 400, or 600 on buttons | `text` |
| Hints, times | 13px | 400 | `text-3` |
| Group label, count, tag | 12px | 500–600 | See the component |

Write labels in sentence case, not in capitals.

## Components

Each has a class in `css/components.css`.

- **Main button** `ad-button`: cobalt with white text, one per view. Hover: `cobalt-dark`.
- **Quiet button** `ad-button-quiet`: `soft` with `text`. Everything that isn't the main action.
- **Icon button** `ad-icon-button`: no fill until hovered. Line icons, 18px, 1.7px stroke. Always give it a name for screen readers.
- **Navigation item** `ad-nav-item`: the current one has the cobalt tint, `cobalt-dark` text and weight 600.
- **List row** `ad-row`: 42px high with a `line` below.

| Row | Looks like |
| --- | --- |
| New | Pink dot, title in 650, `text` |
| Seen | No dot, weight 400, `text-2` |
| Hovered | `hover` fill |
| Selected | `teal-tint` fill, 4px `teal` edge on the left, title in 650 |

- **Input** `ad-input`: focus replaces the outline with 2px `cobalt`.
- **Tag** `ad-tag`: 12px, no outline.
- **Message** `ad-message`: outlined card in the color of the result, starting with the word: Sent, Warning, Error.

## Accessibility

- Text has a contrast of at least 4.5:1, main text at least 7:1. `tools/build.py` checks every pair listed under `contrast` in `tokens.json`; add a pair there before using a new one.
- Input outlines and the dot have at least 3:1. The card outline is fainter, so nothing may depend on it alone to be found or used.
- A state never depends on color alone: new is also bold, selected also has an edge, and a message also has a word.
- Keyboard focus is a 2px cobalt outline. Never remove it.

## In other media

- **Native apps:** use the token values, the platform's own font and controls, and keep cards, outline and accent jobs.
- **Slides:** Poppins, `frame` as the background, one cobalt title, content in white outlined cards. Scale sizes up together.
- **Print:** white paper, keep the outlines, drop the tints that carry no meaning.
- **Charts:** cobalt first, then teal, then pink, with labels in `text`. Label the series directly, since teal is light.

## Relation to the report style in dev-suite

`an-dr-convention-html-repo-style` in dev-suite styles generated reports from the same agramakov.me palette. It uses gray text, a gray page and pink links. This design is for things people work in: darker text, white page, cobalt links, and pink only for what is new. Use one or the other on a page, not both.

## Not defined yet

Dark mode. Don't invert the values: it needs its own surfaces, tints and contrast pairs.

## Checklist

- [ ] Every panel is a white card with a `card-edge` outline and space around it
- [ ] No shadows, gradients or blue-gray neutrals
- [ ] Main text is `text`, and nothing readable is lighter than `text-3`
- [ ] One main button per view
- [ ] Teal only for the selected item, pink only for what is new, apart from tags and charts
- [ ] Each state has a second sign besides color
- [ ] Focus is visible with the keyboard
- [ ] Every new color pair is in `tokens.json` and passes the check
- [ ] Works at phone width without scrolling sideways
