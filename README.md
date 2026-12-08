# Who wrote this?

A 90-minute guest lecture for *Generative AI and British Culture* (Master SE in Anglophone
Cultures, ENM.03572UB, Institut für Anglistik, University of Graz). 43 slides, reveal.js, with
speaker notes on every content slide.

**The argument:** every authenticity test ends up deciding which voices count as real, and that
decision is the one thing a detector cannot make for us.

## Open it

```bash
cd ~/Projects/ai-british-culture-lecture
python3 -m http.server 8765
# then http://localhost:8765/
```

`F` fullscreen, `S` speaker notes (source, numbers, what to say), `O` grid, `?` all keys.
The file cannot be opened from disk: the browser will not serve it from `file://`.

## What is here

| file | what it is |
|---|---|
| `index.html` | the deck. One hand-written `<section>` per slide, inline `<style>`, one slider script |
| `SOURCES.md` | every number on every slide, its provenance, and the claims the lecture deliberately does not make |
| `METHODS.md` | how the deck was made: house style, rubric, blind-review protocol, failure modes |
| `IMAGES.md` | every image: what it is, who made it, the licence, where it is used, and how it was treated |
| `assets/` | the plates and cutouts, all public domain or CC0, all recoloured to the deck ink |
| `sourcing/` | find, download and treat the images; `provenance.json` is the machine record |
| `deck-as-projected.md` | the slide text without notes, generated for the blind readers |
| `out/who_wrote_this.pdf` | 43-page export |
| `assets/` + `sourcing/` | images and the scripts that make them (see `IMAGES.md`) |
| `qa/` | slide images at 100 dpi, for visual checks |
| `export.js` | PDF export (puppeteer-core + Chrome) |
| `audit.js`, `audit2.js` | layout checks: overflow, clipped text, escaping elements, uneven columns |
| `vendor/` | reveal.js and the three fonts, vendored so the deck works offline |

Regenerate the text extract after editing slides (the input to blind review):

```bash
python3 extract.py
```

Export a PDF and check every page as an image:

```bash
node export.js && pdftoppm -jpeg -r 100 out/who_wrote_this.pdf qa/s
```

## The six parts

| | part | slides | minutes |
|---|---|---|---|
| 0 | Cold open: one passage, one vote | 2–4 | 7 |
| I | The test is older than the machine (Ossian, Chatterton, Ireland; object vs pattern) | 5–7 | 7 |
| II | A market that stopped noticing (Kindle, *Daggermouth*, readers, the AO3 tag) | 8–13 | 14 |
| III | The scandal machine (the mechanism, six cases, Mertens, Falade, the canon of tells) | 14–19 | 18 |
| IV | People are also making things (mediated authorship, A Humument, Johnson, Vara, Marche, the survey, reading with it) | 20–26 | 11 |
| V | How would you know (provenance, predictability, classifier, distribution; the threshold; the scale) | 27–37 | 20 |
| VI | What the test does (consequences, the research agenda, three scenarios, close) | 38–42 | 14 |

Four moments where the room does something: the blind vote (slide 2), the editor's dilemma in
pairs (slide 18), the threshold slider (slide 32), and the three authorship scenarios
(slide 41).

## Before teaching it

1. Read `SOURCES.md`, especially the last section. Do not strengthen a claim under questioning.
2. Slide 3 names a living author. Say the denial in the same breath as the score.
3. The CBC prize body stands by its jury. Do not imply a finding of misconduct; there is none.
4. Slide 32's percentages are drawn, not measured. If a student asks, say so before they do.
5. Slide 40 is a research plan with no results. Say that plainly.

## Editing

- One message per slide; the heading is the message and ends with a full stop.
- Body copy under about 25 words. The paragraph goes in the note.
- Numbers carry a source on the slide and the provenance in the note.
- Palette in `:root`. Cards are 2px ink on paper; the coral is for the thing being argued.
- After any edit: `node export.js`, then look at the changed pages in `qa/`, not at the markup.

## Rebuilding an image

```bash
python3 sourcing/download.py     # re-fetch the originals (cached in sourcing/orig/)
python3 sourcing/make_assets.py  # plates, cutouts, contact sheet
node export.js                   # then look at the pages, not the markup
```

## Known open items

- No literature-side reader has reviewed it yet; four blind readers (cold student, cold technical,
  hostile, fact-checker) did, and their findings are logged in `METHODS.md` §9.
- Timing in the table above is a plan, not a measurement. Rehearse against a clock.
- Slide 25 cites one study as an example of a direction; it is not a survey of the field.
