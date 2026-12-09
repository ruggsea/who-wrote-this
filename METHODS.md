# How we make a lecture deck

Collected 2026-12-04 from: `fundamentals-of-llms/slides/STYLE.md`,
`persona-sweep-talk-site`, `post-training-talk`, the `schematic-slides` skill, the
`declauding` skill, and a planning critique from Gemini on this deck. Use this file as
the checklist; the deck it produced is `index.html` here.

---

## 0. Pick the house style first

Two exist. Both are reveal.js, both 1600×900, both paper-and-ink. They are not
interchangeable.

| | Course style | Talk style |
|---|---|---|
| Repo | `fundamentals-of-llms/slides` | `post-training-talk`, `persona-sweep-talk-site` |
| Source | one markdown file per deck + `theme/llm-course.css` | hand-written HTML sections + inline `<style>` |
| Type | Baskerville throughout | Space Grotesk (display), Source Serif 4 (italic asides), JetBrains Mono (labels, numbers) |
| Image | public-domain engravings on dividers | SVG schematics; engraving cutouts only on title/closing |
| Feel | a printed book | a lab notebook |
| Good for | a 14-week course, continuity across weeks | a single argument, one hour, diagrams that carry the claim |

A guest lecture in a literature seminar is one argument, so it uses the **talk style**.

## 0b. The shape this deck actually uses

The lecturer's brief, said plainly: literature and AI are already mixing, in published fiction and
in fan fiction; there are scandals about both; then a very small technical excursion into how you
would tell; then the Pangram trouble; then what it means for us; then his own work on detection in
fiction. One narrative, ninety minutes, no jumping.

That is the order in the deck, and it is a better order than the one I built first. So the rule
that comes out of it:

**Build the acts in the order the lecturer would say them out loud**, then check that the headings
alone tell the same story. My first version had a defensible intellectual order (history, market,
scandal, practice, method, consequence) and it was not the lecturer's order, which means it was not
the lecture. The literary history did not disappear; it shrank to one slide inside part three,
where the question "how would you tell" needs a precedent.

## 1. Narrative before pixels

1. **One claim for the whole talk, written as a sentence you could disagree with.** If you
   cannot write it, the talk is a tour, not an argument.
2. **Five acts, each ending on a question the next act answers.** Write the act list and the
   time budget before any slide. Ninety minutes = about 30 slides, of which 4–6 are
   dividers/title/closing.
3. **One message per slide.** The heading is the message, a full sentence with a full stop.
   Everything else on the slide is evidence for it: one figure, one diagram, one table, or
   at most five bullets. Two messages = two slides.
4. **The "and then?" test.** Read your headings alone, in order. They must form a paragraph.
   If two consecutive headings could swap places, one of them is decoration.
5. **Setup and payoff, never repetition.** A fact introduced in act 1 may be *explained* in
   act 3, and you say aloud that you are paying it off. Two slides that tell the same story
   are one slide too many.
6. **Cut the catalogue.** Six scandals in a row is a news ticker. One map slide for the set,
   then two deep cases that carry different arguments.
7. **Audience-specific ladder.** For a literature MA: literary history and theory at full
   speed, no definitions of close reading; every technical term earned with an example
   first. For a CS course: the reverse.

## 2. Text discipline ("as little text as possible")

- A slide is a headline plus evidence. Aim for **under 25 words of body text**, excluding
  axis labels, numbers and captions.
- No paragraph on a slide. If it is a paragraph, it is a speaker note.
- Sentences, not fragments, in headings and bullets: "The detector cannot show its
  evidence." not "Black box".
- Numbers carry a unit and a source; the source lives in the note and in small type on the
  slide.
- Do not define words the room already owns. Do not explain a plot the room has seen.
- Every slide gets speaker notes with: the source, the number's provenance, what to say,
  and what is taken on trust. Notes are where the paragraph went.

## 3. Visual grammar (talk style)

- **Palette, fixed:** paper `#F4F1E8`, ink `#173033`, muted `#71807D`, line `#B9C1BA`,
  coral `#E45F4D` (one per slide, for the thing being argued), cyan `#67C6C8` (the human
  side), teal `#237E7B`, gold `#E8B44E`.
- **Shapes, few and repeated:** 2px ink border, `rgba(255,255,255,.48)` fill, hard offset
  shadow `8px 8px 0 var(--paper2)`, no rounded corners, no gradients except the one axis
  rule.
- **Diagrams are SVG, hand-written, in the slide.** No exported chart images, no matplotlib
  unless the data is real and dense. A schematic gets the word "schematic" in the footer.
- **Arrows:** shaft ends at the base of the head (`refX=0`), head close to the target, same
  weight everywhere. Inspect at 2× zoom after rendering.
- **Type sizes:** h1 66px, h2 46px, card h3 27–34px, body 20–25px, mono labels 14–17px.
  Nothing below 13px except footers.
- **Fragments** for build-ups (one idea per click), **auto-animate** for a shape that grows
  or a number that changes. No slide transitions.
- **Cutouts** only on title and closing, public domain, transparent background, checked
  against the actual paper colour.

## 3b. Images: sourcing, treatment, placement

Added 2026-12-08. The deck had diagrams and no pictures; a lecture on literary culture that shows
no artefacts is arguing about books without ever showing one.

**The workflow, in four steps.**

1. **Find by meaning, not by search term.** Ask what the slide needs to do, then look for the
   object that does it. Johnson needed a face to head the "proof by object" card; a search for
   "portrait engraving" returns thousands of irrelevant faces, a search for the argument returns
   two. `sourcing/lead.py` pulls the lead image of the relevant Wikipedia articles, which is a
   fast way to the canonical object for a named thing.
2. **Check the licence in the file's own metadata**, never in a blog that reused it.
   `sourcing/download.py` reads `LicenseShortName` from Commons and refuses anything not public
   domain or CC0.
3. **Treat every asset the same way.** Two devices only: a *plate* (duotone print with a hairline
   border, transparent outside) and a *cutout* (ink with the paper removed). Both are recoloured
   to the deck's ink. This is what makes a Turner mezzotint, a Diderot line engraving and a
   Reynolds portrait read as one family.
4. **Place one exhibit per slide,** and only where it does a job the words cannot. If the slide
   already has a diagram, it has an image.

**What went wrong, and is now a rule.** The first pass mapped ink to paper and produced a deck of
photographic negatives: every plate came out as a dark rectangle with white lines. Pillow's
`Image.composite` argument order is the trap; `ImageOps.colorize(g, black=INK, white=PAPER)` says
what it does. Second, quantising an RGBA plate to 32 colours turned the transparent surround into
a black rectangle, which showed as a panel behind an oval. The build now tests the corner pixel
after quantising and falls back to full RGBA if transparency was lost. Third, a plate placed on a
dark divider showed a rectangle of *slightly wrong ink*, because the scan's paper maps to
near-ink rather than ink; the fix is to clamp the scan's whites to exactly the target paper before
colorising.

**Placement, in one sentence each.** Title: the anonymous silhouette, because the lecture is about
judging a person from an outline. Part one: Wallis's Chatterton, full bleed, because a forger died
and that is the cost the whole argument is about. Two proofs: Johnson and Malone as matching
cameos, because they are the two methods with two faces. The flood: Diderot's type case, because
the flood is a printing problem before it is a machine problem. Part five: Hooke's microscope,
because detection is an instrument that promises to show what the eye cannot. Eleven words: Bell
Rock after Turner, because the models keep writing lighthouses and the room should see one.

**Deliberate deviations from the course style guide.** STYLE.md allows cutouts on statement, lab
and reading slides only, at most one per slide. This deck puts a plate on a divider, a plate on a
content slide, and a full-bleed painting behind a divider. The reason is that the deck is about
objects and evidence, and a lecture that never shows an object is making a claim it does not
illustrate. The restraint that matters is kept: one image per slide, one palette, two devices,
nothing decorative.


## 4. Interaction budget

One room-does-something moment per 20 minutes, and each must produce a *decision*, not a
show of hands for its own sake. This deck uses four:

1. Blind read of two passages, vote, name the tell.
2. Pairs decide an editor's dilemma (drop / publish / demand what proof).
3. Base-rate guess, then reveal.
4. Classify three authorship scenarios, then argue the line.

Real controls (a slider, a toggle) are worth one slide each; fake interactivity ("click to
see the answer") is a fragment and should be marked up as one.

## 5. Voice

Ruggero's rules, plus the declauding pass:

- Plain declarative sentences, short, one idea each. Specific over general: a number, a name,
  a date.
- Banned: "delve", "leverage", "landscape", "journey", "crucial", "powerful", "unlock",
  "it's worth noting", "let's dive in", "robust", "significant" (without a number),
  "seamless".
- No "not X, but Y" constructions; no em-dash drama; no forced triads; no aphoristic closer.
  (Yes, the irony: the "AI tell" slide lists exactly these. Quote them as specimens, never
  use them in your own prose.)
- British or American spelling, consistent within the deck. This one is British.
- Say what is on trust: "the paper reports", "n=1", "schematic".
- Address the room as "you", the work as "we".

## 6. Scoring rubric

Score each deck 1–5 per row. Ship at ≥ 4.0 weighted and no row below 3.

| # | Criterion | Weight | 5 looks like | 1 looks like |
|---|---|---|---|---|
| 1 | **Single argument** | 3 | One sentence on the title slide; every act advances it | Topics in a list; could be reordered |
| 2 | **Headings carry the claim** | 3 | Reading the headings alone gives the argument | Noun-phrase headings ("Detection") |
| 3 | **Evidence density** | 2 | Every claim has a figure, number, name or specimen | Adjectives standing in for evidence |
| 4 | **Text economy** | 3 | ≤25 words body copy; nothing duplicated in the notes | Paragraphs read aloud |
| 5 | **Ladder for this audience** | 3 | Example → picture → plain sentence → term, in that order | Technical terms before the thing they name |
| 6 | **Factual accuracy** | 4 | Every number traced to a source, correct as stated | One soft number or invented attribution |
| 7 | **Fairness to the accused** | 3 | Names the evidence *and* its limits; every accused stated as accused | Presents a detector score as proof |
| 8 | **Visual craft** | 2 | Consistent palette, aligned, legible at 10 m, arrowheads clean | Clip art, off-grid, 11px type |
| 9 | **Interaction** | 2 | Each active moment forces a decision | "Any questions?" |
| 10 | **Voice** | 2 | Reads like Ruggero; no banned words; no AI tics | Generic lecturer prose |
| 11 | **Timing** | 2 | Act times sum to the slot with a break | 45 slides for 20 minutes |

Weighted score = Σ(score × weight) / Σ(weight).

## 7. Blind review protocol

The point of a blind reader is that they cannot be polite about a deck they were told is
good. Procedure:

1. **Recruit four readers with different ignorances**, not four generalists:
   - **Cold student** — MA in literature, has never heard of perplexity or Pangram.
   - **Cold technical** — knows LLMs, knows no literary theory.
   - **Hostile reader** — a sceptic whose job is to find the overclaim.
   - **Fact-checker** — checks every number and attribution against the sources.
2. **Give them the deck and nothing else.** No outline, no "we think it works", no
   explanation of what a slide means. If a slide needs an explanation to be understood, that
   is the finding.
3. **Ask fixed questions**, in this order, and do not let them skip:
   - Where did you stop understanding? Quote the slide.
   - Which word appeared before the thing it names?
   - What is the one thing you will remember tomorrow? Write it in one sentence.
   - Which slide would you cut, and which needs a second slide?
   - If you were the author accused on slide N, what would you say?
   - Score the rubric rows you can judge.
4. **Read the notes after, not during** — the notes must not rescue the slides.
5. **Log every hit, fix, re-ask the same reader.** A blind review that is not re-run is
   theatre.

## 8. Build, render, verify

1. `python3 -m http.server 8765` and open `http://localhost:8765/` (reveal fetches nothing
   from disk under `file://`).
2. `node export.js` → PDF in `out/`.
3. `pdftoppm -jpeg -r 110 out/deck.pdf qa/slide`, then **look at every page** as an image.
   Contact sheet first for rhythm, then full size for the slides with arrows, tables, or
   small type.
4. Check: no overflow, no line crossing a label, arrowheads not buried, footers aligned,
   nothing at 11px, no slide with two competing centres of gravity.
5. Only then claim it is done.

## 9. Blind review of this deck: what it caught

Four blind readers (cold literature MA, cold technical, hostile novelist, fact-checker), given
`deck-as-projected.md` and nothing else, plus a planning critique from Gemini on the act structure
before drafting. Scores are the weighted rubric from §6.

| row | weight | cold MA | cold technical | hostile | fact-checker |
|---|---|---|---|---|---|
| single argument | 3 | 4 | 4 | 4 | – |
| headings carry the claim | 3 | 3 | 4 | 4 | – |
| text economy | 3 | 2 | 3 | 3 | – |
| ladder for the audience | 3 | 3 | 3 | 4 | – |
| factual accuracy | 4 | – | 3 | – | 2 |
| fairness to the accused | 3 | – | – | 3 | 3 |
| visual craft | 2 | – | – | – | – |
| interaction | 2 | 4 | – | – | – |
| voice | 2 | – | 4 | 4 | – |
| timing | 2 | – | – | 3 | – |

**Fixed because of them.** The false-positive rate appeared as three different numbers across three
consecutive slides (1 in 24,000, then 0.4 %, then 1 in 10,000). That is the number the whole
argument rests on, and a careful listener would have caught the speaker shuffling it. The scale
slide now shows both published rates and the arithmetic for each. Two invented magnitudes
("trillions of words", "thousands of comparisons") went. "The market added books nineteen times
faster" was wrong arithmetic (19.2× vs 8.9× is about twice) and became "twice as fast". The claim
that users and casualties of these tools are "the same people" was replaced with what the survey
actually shows, which is overlapping trades. "She has offered no manuscript" was unsourced and
became a jibe at a named author; cut. "Johnson · 1775" was the wrong year. The Elara Voss heading
asserted that a person does not exist, which no source supports; it now says the name belongs to
nobody, which is what Read argues. The reading list was rebuilt at readable size.

**Fixed because of the layout audit.** Duplicate slide numbers (reveal's own number plus the
footer's), a CSS descendant selector that drew three rules instead of one, axis labels sitting on
the axis line, and a slider whose default showed a 47 % miss rate, which is not a trade-off a
presenter wants to open on.

**Not fixed, and known.** The cold MA student found the text still heavy on slides 3, 16 and 30;
those are card grids, where the words are short but numerous. The hostile reader thinks the closing
research agenda is asking the humanities to staff a new detector and called it the moment they would
walk out. That is a real objection to the ending, and the deck answers it in the notes but not on
the slide. If it is raised in the room, the honest answer is the one in the notes: the proposal is
a plan, not a result, and its whole point is that the output has to be contestable by a reader.

**Added because of the fifth reader.** Gemini read the finished deck as a professor of English.
Its verdict was 7/10, and its main finding was a hole in the middle of the argument: the deck
attacks a Romantic idea of solitary authorship ("a book issues unmodified from one mind") without
ever naming it, defending it or dating it. Every scandal in part three rests on that premise, and
the Ezra Pound case on slide 41 arrives too late to be more than an ethical puzzle. Hence slide 21,
on Foucault's author-function, ghostwriting, house styles and Pound's edit. The same read caught
that the canon-of-tells slide was credited to Johnson's object test when it is Malone's pattern
test, that "an old British genre" overstated two post-war avant-garde works, and that slide 25 was
telling a literature department what its job was. All four are fixed. Its remaining objection, that
the closing research agenda is a category error, is answered on the slide now, not only in the notes.

**The one thing three of four readers said independently:** the burden-of-proof slide (15) and the
"accusation costs a screenshot, a defence costs a career" line are the strongest material in the
deck. If the talk has to be cut to thirty minutes, that is what survives.

## 10. What I would do differently next time

1. Write `SOURCES.md` **before** the slides, not after. Half the fact-check findings were claims
   that were true and unrecorded, which is a needless risk on a slide in front of forty people.
2. Put the false-positive rate on exactly one slide and never re-quote it from memory elsewhere.
3. Give the vision reviewers a working model before starting. Two of the four vision agents failed
   mid-run with an auth error, so half the visual check was done by reading images myself.
4. Time a rehearsal before the first delivery. The act budget is a plan; a clock is a measurement.

## 11. Failure modes seen in the wild

| Symptom | Cause | Fix |
|---|---|---|
| Deck feels like a tour | No single claim | Write the claim, delete slides that do not serve it |
| Room stops taking notes | Paragraphs on slides | Move to notes, keep the number |
| Literature audience bristles | Sneering at genre fiction or fanfic | Separate industrial extraction from reader communities |
| Technical audience bristles | Hand-waving the maths | One honest threshold slide beats four metaphors |
| Accusation slide feels unfair | Detector score presented as verdict | State it as an allegation, name who disputes it, give the counter-evidence |
| Last 15 minutes vanish | Act times not budgeted | Put the clock in the act list, cut an act, not a sentence |
| Slides read like AI | Defaults: triads, "not X but Y", verdict headers | Declauding pass, then a blind reader |

## 12. Rebranding for a literature seminar (2026-12-08)

The deck had been built in the visual language of the talks (Space Grotesk, cards, stat rows,
bar charts). It was legible and it was wrong for the room: a lecture for literature students that
looks like a consulting deck teaches them to read numbers as evidence and to distrust the page.

**What changed, and why.**

| old | new | reason |
|---|---|---|
| Space Grotesk display, Inter labels | EB Garamond throughout, mono only for folios and addresses | a book face, not a product face; the room reads Garamond for three years |
| teal ink `#173033` | warm near-black `#1C1A16`, paper `#F7F2E4` | ink on stock, not a brand palette |
| coral accent | vermilion `#B4392C` | rubrication, the red a scribe uses for the word that matters |
| cards with borders and rules | prose in a measured column | nothing on the page should look like a container |
| stat rows, bar charts, "×19.2" | numbers as sentences: "Books grew nineteen times. Money grew nine." | a chart is an argument by assertion; a sentence can be argued with |
| footer bar with commentary | a citation line, small, bottom left; folio bottom right | the foot of a page holds the citation and nothing else |
| 42 slides | 34 | fewer, and each one lighter |

**The rules that came out of it.**

1. No chart on any slide. If a number matters, it goes in a sentence, or alone in Garamond.
2. Every image is either a pasted slip (journalism), a first page (research), or an engraving
   (public domain). Nothing decorative.
3. The foot of the page carries the source. Commentary goes in the notes.
4. Cutouts must mean something. A manicule means "now you". A silhouette means physiognomy.
   A type case means the press. If the object has no job, it is out.
5. No scheduled discussion slides. The lecturer decides when the room talks; one slide of
   questions exists at the end in case the clock leaves a gap.

**What was kept from the old decks.** The use of public-domain engravings as cutouts, and the
habit of typesetting evidence as a clipping with its address. Everything else was rebuilt.

