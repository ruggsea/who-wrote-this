# Sources

Every number that appears on a slide, with the place it comes from and how firm it is.
Where a claim is contested, the slide says so; this file says why.

## The case the lecture opens with

- **"A Season of Crows" won the 2026 CBC Short Story Prize.** CBC Books, prize page and author
  page, April 2026. 3,100 submissions; jury Maria Reva, Terry Fallis, Tracey Lindberg;
  CAN $6,000 plus a Banff residency. Judged anonymously.
- **Pangram returned 100 % AI-generated, high confidence.** Discordia Review, "CBC Prize-winning
  poem AND short story flag as 100% AI", 2026. The same post reports the *poetry* winner,
  Adam Keith Johnston's "The Hydrangea", also at 100 %. The CBC's response, quoted there, is a
  statement about trusting the waiver and the integrity of its judging.
- **The accused author's position.** Luna has said she wrote it; no published finding exists
  against her. The lecture states the allegation and the denial, and does not adjudicate.
- **The excerpt on slide 2** is the opening of Luna's story, two paragraphs, verbatim from the
  CBC Books page. Quoted for the blind-read exercise, with no attribution shown to the room.

## The British spine

- **Ossian.** James Macpherson, 1760–63. Samuel Johnson demanded the original manuscripts from
  1773 and never received them; the Highland Society inquiry reported in 1805. The lecture says
  only "no manuscript ever produced".
- **Rowley.** Thomas Chatterton, 1769–70; the poems attributed to a 15th-century monk. Chatterton
  died in 1770, aged 17.
- **Vortigern.** William Henry Ireland, 1796; the play was staged at Drury Lane and withdrawn after
  one night. Edmond Malone's *An Inquiry into the Authenticity of Certain Miscellaneous Papers*
  (1796) is the refutation by spelling, orthography and anachronism.
- **A Humument.** Tom Phillips, 1970–2016, over W. H. Mallock's *A Human Document* (1892); five
  editions; the protagonist Bill Toge appears only where the source has "together"/"altogether".
- **The Unfortunates.** B. S. Johnson, 1969; 27 sections in a box, first and last fixed.

## The market

- **Elara Voss.** Max Read, "Who is Elara Voss?", Read Max, 2025. 62 titles credited to the name
  on Amazon at the time of writing; no US birth record; no book with the name before 2023; the
  name appears across GPT, Claude, Gemini, Llama, DeepSeek and Grok.
- **The Kindle study.** Tuhin Chakrabarty et al., "Generative AI floods and dilutes the market for
  books", arXiv 2607.20349 (v3, August 2026). 14,419 self-published genre ebooks, 2023–2026,
  matched to daily sales. Detected AI text > 25 %: 20 % of the catalogue, 12 % of sales, 10 % of
  genre bestsellers. Selling books grew 19.2-fold, quarterly revenue 8.9-fold. Overlap with other
  books rises with revenue for AI-flagged titles and shows no such gradient otherwise.
  Caveat: all of this rests on one detector's scores, which is the subject of part five.
- **Daggermouth.** *The Atlantic*, "Is 'Daggermouth' the First Bestselling AI Novel?", July 2026.
  H. M. Wolfe; 60 % per Pangram on the study's data set; Simon & Schuster, seven figures. The
  shared sentence from chapter 27 and the chapter-38 line are quoted in that piece. Wolfe
  denies using AI; her lawyer's statement is quoted there. The sequel is due 2027.
- **Readers.** Melanie Walsh et al., "AI Fiction in the Wild", arXiv 2606.22748. More than a third
  of 500,000 WildChat conversations involve fiction generation; about 7 % of users do it; a small
  group of "infinite story demanders" dominates. OpenAI/NBER's estimate for fiction prompts alone
  is 1.4 %, excluding role-play. WildChat is self-selected and not representative.
- **AO3.** *The Verge*, "The fanfiction community is at war with AI — and itself", July 2026. The
  `font-claude-response-body` class is injected on copy from Claude's web interface; the skin
  turns the page red; pasting the same text by hand removes the signal.

## The scandals

- **Shy Girl.** *The Guardian*, 20 March 2026; Hachette withdrew Mia Ballard's novel days before
  its US release.
- **Commonwealth Short Story Prize.** *The Guardian*, 20 June 2026 (Granta stops publishing the
  winners); AP, 22 May 2026; *Vulture*, 19 May 2026. The Commonwealth Foundation reviewed and
  backed its finalists; Granta withdrew from external publishing partnerships.
- **Prix Goncourt.** *The Guardian*, 25 September 2026: Thélyson Orélien dropped by Les Éditions
  du Boréal after AI use was found in early versions of the manuscript.
- **Jerry Falade.** Kathleen Schmidt's newsletter, November 2026, carrying Falade's essay "Me and
  my AI against the world". The Yorùbá proverb *Òwe lẹ́ṣin ọ̀rọ̀* and the 12:15 a.m. WhatsApp
  message are from that essay. His deal was reported as seven figures and collapsed.
- **Kathryn O'Connor Mertens.** *Publishers Marketplace* and Jane Friedman, "Early Drafts and
  Process Notes Prove Little to Nothing About Authors' AI Use", November 2026. Reported that
  Cornerstone (Penguin Random House UK) ran the manuscript through Pangram, and that the author
  presented 11 drafts, character notes and plotting plans without clearing the suspicion.
- **The "AI tells" list.** Circulated in fandom and in publishing; *The Verge* names the em dash,
  "it's not X, it's Y" and purple prose. Presented on the slide as a canon, not as a finding.

## Detection

- **Pangram 4.** Pangram Labs technical report, arXiv 2607.27183, July 2026. AUROC 0.9916; false
  positive rate 0.0041 % (about 1 in 24,000); false negative rate 0.3396 %; per-token labels over
  {human, AI-assisted, AI-generated}; synthetic mirrors for training; humanisation detection as an
  auxiliary task; scope limited to open-ended prose of at least 50 words with output longer than
  input. The benchmark is the company's own.
- **The CEO's own limits.** Max Spero, quoted in *The Atlantic*, "America Has a Pangram Problem",
  May 2026: false negatives nearer 1 in 70; the internals are "pretty uninterpretable"; the tool
  should "never be the ending arbiter". The same piece reports the false flag on Taylor Lorenz,
  the three *Wall Street Journal* op-eds (two authors had used AI to revise), and the encyclical.
- **The 30,000.** Arithmetic on the published 1-in-10,000 rate across 300 million pieces of
  student writing, from the same piece. The population is hypothetical; the multiplication is not.
- **Elias.** Sil Hamilton and David Mimno, "Elias in the Lighthouse, Again?", EMNLP 2026
  (arXiv 2605.26492). 20,000 stories, four models, five prompts; 11 words in 88.3 % of stories;
  "lighthouse" in 51.2 %; at least one of lighthouse/Elias/keeper in 66.6 %. The authors attribute
  the words to preference data rather than pretraining, and argue for the outsized effect of small
  datasets under strong alignment.
- **Narrative flattening.** Zehan Li, Yutong Zhu, Siyang Wu, Honglin Bao, James Evans, EMNLP 2026,
  pages 55222–55251. Four OLMo 32B checkpoints (base, SFT, DPO, RLVR); StoryStar, TMAS, *The New
  Yorker*; thematic motion, affective prevalence, linguistic diversity. The figure on the slide is
  a schematic of the reported direction and ordering, not the paper's own values.
- **Rare expressions.** Five-word sequences shared between books by different authors and almost
  absent from human writing, from the Chakrabarty study as reported in *The Atlantic*.

## Practice

- **Vauhini Vara, "Ghosts".** *The Believer*, August 2021. Nine movements; she wrote the openings,
  GPT-3 continued; the model's share falls as the piece proceeds. The editorial note on changes is
  in the published piece.
- **Stephen Marche, "Death of an Author".** Pushkin Industries, 2023, under the pseudonym Aidan
  Marchine; three systems (ChatGPT, Sudowrite, Cohere); about 95 % machine-written by the author's
  own account. His companion essay, "The Future of Writing Is a Lot Like Hip-Hop", *The Atlantic*,
  May 2023.
- **Taroko Gorge.** Nick Montfort, 2009, a short Python poetry generator with a large remix
  culture; the lineage is Dada, Surrealism, Fluxus, Oulipo (Rettberg, *Combinatory Poetics*).
  Mentioned in the notes rather than on a slide.
- **Society of Authors survey.** January 2024, about 800 respondents: 22 % had used generative AI
  in their work, 31 % to generate ideas; a third of translators and a quarter of illustrators
  reported losing work. Self-selected, UK, 2024.
- **Reading with a model.** Beaufoy, Kjær et al., *Digital Scholarship in the Humanities* 41(4),
  2026: semantic retrieval plus a GPT-4o-based evaluator over ninety novels set in Paris,
  1838–1928, for interactions between lighting and emotion.

## Claims the lecture deliberately does not make

- That any named author used AI. Every case is stated as an allegation, with the denial, where a
  denial exists.
- That Pangram's published error rates are wrong. They are the company's own measurements on the
  company's own benchmark; the lecture's point is what a rate means at scale and on unfamiliar
  texts, not that the number is fabricated.
- That the "AI tells" are imaginary. Several are genuinely more frequent in model output, because
  post-training rewards them (that is the Hamilton/Mimno and Li findings). The claim is that a
  difference in frequency is not proof of authorship.
- That author-relative detection works. The research agenda on slide 33 is a plan; there are no
  results.

## Additions since the first draft (claims a fact-checker pulled up)

- **Banff residency, two weeks.** From the CBC Books prize page, which also says the prize "marks
  her first public literary recognition". Both are now sourced rather than inferred.
- **Johnson's demand, 1773.** Johnson's *A Journey to the Western Islands of Scotland* is 1775 and
  the slide originally carried that date; the demand for the manuscripts was made during the 1773
  tour. The slide now says 1773. The claim that Johnson distrusted the material *because* it was
  Gaelic is an interpretation, and it sits in the notes, not on the slide.
- **Four countries.** Falade's own essay states fourteen publishers in a US auction and
  multi-round auctions in Germany, the UK and Ukraine. The slide says "four countries", which is a
  compression of that; if challenged, quote the essay.
- **"Hallmarks of AI writing".** This phrase is in Falade's essay, quoting what agents reported.
- **The Amazon rankings.** "Ranked first in Amazon's science-fiction romance category" and months
  on the *USA Today* list are from *The Atlantic* piece, not from the study.
- **Oulipo, 1960.** Founded in 1960 by Queneau, Le Lionnais and others. Used once, as a date.
- **Burrows' Delta, 2002.** John Burrows, "Delta: a Measure of Stylistic Difference and a Guide to
  Likely Authorship", *Literary and Linguistic Computing* 17(3), 2002.
- **"Il miglior fabbro".** Eliot's dedication of *The Waste Land* to Ezra Pound, from Dante,
  *Purgatorio* 26.
- **Hayles, cognitive assemblage.** N. Katherine Hayles, *Unthought: The Power of the Cognitive
  Nonconscious*, 2017.
- **The Society of Authors figures** are per-trade percentages from one survey; the deck no longer
  claims the same individuals are both users and casualties, only that the trades overlap. The
  survey cannot show overlap and does not.
- **The two Pangram rates.** 1 in 10,000 is what the company's CEO gave *The Atlantic* in May 2026;
  1 in 24,000 (0.0041 %) is the Pangram 4 report of July 2026. The deck shows the arithmetic for
  both instead of picking one, because the difference is itself the point.
- **The slider's numbers are not measurements.** The 2.0 % / 14.8 % pair is computed from two
  normal densities drawn on the slide to show the shape of a trade-off. The slide says so in its
  footer. Do not quote them as Pangram's operating point.

## Part four, the authorship frame

- **Barthes, "La mort de l'auteur", 1967** (English 1968); **Foucault, "Qu'est-ce qu'un auteur?",
  1969** (English 1977). The slide uses Foucault's "author-function": the name classifies,
  attributes and assigns liability. Both are named, neither is quoted.
- **Pound and *The Waste Land*.** Pound's edits cut the manuscript by roughly half; Eliot's
  dedication reads "il miglior fabbro", from Dante, *Purgatorio* 26. Collaboration with a named,
  uncredited co-author is the ordinary case in literary history, which is the slide's argument.
- **One 2026 study of reading with a model.** Beaufoy, Kjær et al., *Digital Scholarship in the
  Humanities* 41(4), 2026; ninety novels set in Paris, 1838–1928. Named on the slide, cited here.
- **The positive predictive value.** Not a source but a caveat the lecture owes its audience: a
  false positive rate alone cannot say what share of flagged texts are innocent. That depends on
  prevalence, and the slide now says so in its footer and its notes.

## The clippings on the slides

Every clipping on a slide is typeset from the article: masthead-style outlet name, date, the
article's own headline, one short quoted sentence, and the URL. None of them is a screenshot.
A screenshot would reproduce a layout I have no licence for; a quotation with the link lets
anyone in the room check the sentence in ten seconds. The headline is the newspaper's, not mine.

| slide | outlet | date | headline as printed | link |
|---|---|---|---|---|
| 03 | Discordia Review | 2026 | CBC Prize-winning poem and short story flag as 100% AI | discordiareview.com/p/cbc-prize-winning-poem-story-ai-pangram |
| 06 | Read Max | 2025 | Who is Elara Voss? | maxread.substack.com/p/who-is-elara-voss |
| 07 | The Atlantic | July 2026 | Is “Daggermouth” the First Bestselling AI Novel? | theatlantic.com/technology/2026/07/daggermouth-novel-bestseller-ai |
| 08 | The Atlantic | July 2026 | statement from the author, quoted in the same piece | theatlantic.com/technology/2026/07 |
| 09 | Wired | 2026 | ‘I Like My Big Rat Wife’: Meet the People Using Chatbots to Write Custom Fiction | wired.com/story/chatbot-generated-fiction-i-like-my-big-rat-wife |
| 10 | The Verge | July 2026 | The fanfiction community is at war with AI — and itself | theverge.com/tech/960854 |
| 13 | The Guardian | 20 March 2026 | Hachette pulls horror novel Shy Girl after suspected AI use | theguardian.com/books/2026/mar/20/hachette-horror-novel-shy-girl-suspected-ai-use-mia-ballard |
| 13/15 | The Guardian | 20 June 2026 | Granta stops publishing short story award winners over AI controversy | theguardian.com/books/2026/jun/20/granta-magazine-commonwealth-short-story-prize-ai |
| 13 | Discordia Review | 2026 | CBC Prize-winning poem and short story flag as 100% AI | as above |
| 13 | The Guardian | 25 September 2026 | Thelyson Orelien and the Prix Goncourt | theguardian.com/books/2026/sep/25/thelyson-orelien-goncourt-prize-france |
| 13/17 | Kathleen Schmidt | November 2026 | Author Jerry Falade Reflects on Losing His Book Deal and Being Accused of Using AI | kathleenschmidt.substack.com/p/exclusive-author-jerry-falade-reflects |
| 13/16 | Jane Friedman | November 2026 | Early Drafts and Process Notes Prove Little to Nothing About Authors’ AI Use | janefriedman.com/early-drafts-and-process-notes-prove-little-to-nothing-about-authors-ai-use |
| 15 | Associated Press | 22 May 2026 | AI controversy swirls around Trinidadian writer who won a prestigious prize | apnews.com/article/ai-short-story-jamir-nazir-commonwealth-prize-won |
| 24/29 | Pangram 4 technical report | July 2026 | — (not a clipping; the report) | arxiv.org/abs/2607.27183 |
| 26/30/31 | The Atlantic | May 2026 | America Has a Pangram Problem | theatlantic.com/technology/2026/05/pangram-ai-detection-accuracy/687381 |

Two headlines are shortened on slide 13 to fit a card: the Granta and Falade lines. The full
headlines are in the table above, and the slides say the same thing.

The quotations are single sentences, kept short, with the outlet named on the slide and the
address underneath, which is what quotation for teaching allows. If this deck is ever published
outside a classroom, replace the quotations with links and put the sentence in the notes.
