===== SLIDE 1 =====
Before anything
Have you ever
heard of Pangram?
Then the second question: who has followed this year’s accusations against writers?
1

===== SLIDE 2 =====
The claim
AI is already
in literature.
2

===== SLIDE 3 =====
Shy Girl
The Guardian 20 March 2026
Hachette pulls horror novel Shy Girl after suspected AI use
theguardian.com/books/2026/mar/20
3

===== SLIDE 4 =====
The novels
14,419 books.
arXiv 2607.20349 · Chakrabarty, Liu, Ginsburg & Dhillon
4

===== SLIDE 5 =====
The write-up
The Atlantic July 2026
Is “Daggermouth” the First Bestselling AI Novel?
“Within a few years AI fiction has gone from slop nobody would buy to a seven-figure deal.”
theatlantic.com/technology/2026/07
5

===== SLIDE 6 =====
Daggermouth
“The suggestion that I used generative AI to write Daggermouth is wholly untrue.”
She says the tool is unreliable, and that accusations have consequences. Her publisher says the book went through the usual editorial process.
Chapter 27 the overlap
“They collapsed together, a tangle of sweat-slicked limbs and racing hearts.”
The same sentence is in a self-published ebook by a different author.
Sources: The Atlantic, July 2026; Chakrabarty et al., arXiv 2607.20349.
6

===== SLIDE 7 =====
What we learn from it
A fifth of the catalogue, an eighth of the sales.
Books with machine text are 20 % of the catalogue, 12 % of sales, 11 % of revenue. Books without it: 63 %, 72 %, 73 %.
Chakrabarty et al., Fig. 1c, arXiv 2607.20349.
7

===== SLIDE 8 =====
The deal
Jane Friedman November 2026
Early Drafts and Process Notes Prove Little to Nothing About Authors’ AI Use
janefriedman.com
An author was dropped by her agent after Penguin Random House UK ran the manuscript through Pangram. Eleven drafts, character notes, plotting plans.
Sources: Jane Friedman, November 2026; Publishers Marketplace.
8

===== SLIDE 9 =====
Fan fiction
Readers policing their own archive.
font-claude-response-body
A skin for Archive of Our Own turns the page red when that string is in the text. Present, it proves a paste. Absent, it proves nothing.
It caught a writer whose beta reader had run the draft through Claude. She never opened it.
And the fandom is ferociously against AI. The fics that were flagged were also among the ones readers loved most, and gave their authors standing in the community.
The Verge July 2026
The fanfiction community is at war with AI — and itself
“Fanfic communities have quickly mobilized to publicly name and shame writers whose published works were flagged by the tool.”
theverge.com/tech/960854
The New York Times 30 July 2026
When A.I. Invaded ‘Heated Rivalry’ Fan Fiction, the Meltdown Was Epic
Sources: The Verge, July 2026; The New York Times, 30 July 2026; 404 Media, 2026.
9

===== SLIDE 10 =====
The prizes
Then someone won a prize.
Discordia Review 2026
CBC Prize-winning poem and short story flag as 100% AI
3,100 submissions, judged anonymously. The prize stands.
The Guardian 20 June 2026
Granta stops publishing short story award winners over AI controversy
The magazine ended its external partnerships.
Associated Press 22 May 2026
AI controversy swirls around Trinidadian writer who won a prestigious prize
The Foundation reviewed and kept its winners. He denies it.
Sources: Discordia Review; The Guardian; Associated Press. All 2026. These are allegations, not findings.
10

===== SLIDE 11 =====
1760
This already happened once.
Macpherson
Macpherson publishes poems he says he translated from a Gaelic epic by Ossian, a blind bard. Europe reads it as a national literature recovered from oral tradition.
Samuel Johnson asks for the manuscripts. He never gets one.
Johnson
“Show me the manuscript.” If the file is there, the question is closed. If it is missing, nothing is closed.
Malone
“Show me the anachronism.” Spelling, idiom, dates. Anyone who reads the pages can argue with it.
The test was whether it sounded like the tradition it claimed. That is a test of style, applied by critics in London to a text from the Highlands.
Sources: Macpherson, Ossian , 1760–63; Johnson, A Journey to the Western Islands , 1775; Malone, Inquiry , 1796.
11

===== SLIDE 12 =====
Pangram
Almost perfect.
1 in 24,000 human texts wrongly flagged.
3 in 1,000 machine texts missed. One in seventy, if you ask the chief executive.
0.9916 AUROC, on the company’s own benchmark.
On its own terms it is the best instrument we have.
arXiv 2607.27183 · Pangram Labs
Pangram 4 technical report, 2026. The benchmark is the company’s.
12

===== SLIDE 13 =====
Pangram
And not interpretable.
It labels a manuscript word by word: human, assisted, generated. It can point at the span that looks machine-written.
It cannot say why. The company’s own word for the internals is “pretty uninterpretable”.
The Atlantic May 2026
America Has a Pangram Problem
“A detector that is mostly reliable might in some ways be more dangerous than a broken one.”
theatlantic.com/technology/2026/05/pangram-ai-detection-accuracy
The Atlantic, May 2026; Pangram 4 technical report, 2026.
13

===== SLIDE 14 =====
The uncomfortable version
Either the tool is right, and a machine won a literary prize.
Or the tool is wrong, and the jury preferred machine prose to the human prose in front of it.
So: the models may be good at this now.
Woman of Letters 2026
Expert judges prefer AI writing
“If that was true, then it would indicate that AI is now the equal of a skilled human being when it comes to writing fiction and poetry.”
woman-of-letters.com/p/expert-judges-prefer-ai-writers-over
14

===== SLIDE 15 =====
And it will get weirder
It is going
to get weirder.
15

===== SLIDE 16 =====
The same words
Twenty thousand stories, eleven words.
Elias, Mara, Elara, lighthouse, keeper, clockmaker, librarian
At least one of them in eighty-eight per cent of the stories. Half of all the stories have a lighthouse.
Rare in published fiction. Rare in the training data. Common in the preference data.
arXiv 2605.26492 · Hamilton & Mimno, EMNLP 2026
404 Media 2026
Chatbots keep telling stories about lighthouse keeper “Elias Thorne”
16

===== SLIDE 17 =====
The name
Sixty-two books by a name nobody chose.
Read Max 2025
Who is Elara Voss?
“There are, as of this writing, 62 books credited to an ‘Elara Voss’ available on Amazon.”
maxread.substack.com
No birth record under that name, and no book with it before 2023. Ask any model for a character name and the same handful returns.
17

===== SLIDE 18 =====
The narrowing
Post-training compresses the range.
Four checkpoints of one 32B model. The only difference is post-training. Every step flattened thematic movement, emotion and style — and it flattens professional literary fiction most.
The gap is widest against The New Yorker , narrowest against web fiction.
Li et al., EMNLP 2026 · 2026.emnlp-main.2433
18

===== SLIDE 19 =====
The mechanism
What post-training is.
Pretraining read the internet. The model learns to continue any text.
Post-training show it pairs of answers and say which one a person preferred. It learns to be preferred.
The cost what gets preferred is the middle: the smooth arc, the familiar name, the emotion that arrives on time.
19

===== SLIDE 20 =====
Across families
Different companies, the same names.
Every dot a story. The red ones are the lighthouse stories, and they are spread across the fan fiction, the anime and the erotica.
The word “Elias” appears 52.7 times per million in this model’s stories, 2.7 in a corpus of published literature.
Only 3.8 % of the stories the model met in training left the mark, and that was enough.
Hamilton & Mimno, Fig. 3 and §5, EMNLP 2026.
20

===== SLIDE 21 =====
What this means
The market floods at the bottom while the space of stories narrows at the top.
More books, fewer kinds of book. And the detectors we built to tell them apart are mostly measuring style, against a centre somebody chose.
21

===== SLIDE 22 =====
The readers
Wired 2026
‘I Like My Big Rat Wife’: Meet the People Using Chatbots to Write Custom Fiction
“They know the stories are produced by an AI model, and they don’t care. In fact, that seems to be a big part of the attraction.”
wired.com/story/chatbot-generated-fiction-i-like-my-big-rat-wife
22

===== SLIDE 23 =====
The paper
A third of half a million conversations.
⅓ of 500,000 ChatGPT conversations are people writing fiction: stories, role-play, fan fiction, erotica.
7 % of users do it, and a small group does most of it.
loops the heaviest ask for variations of the same story for months. The authors call them infinite story demanders.
They call the result a solipsistic reader-writer: one person writes and reads, in a loop, with a machine.
Browse the stories yourself:
ai-fiction-wild.com
arXiv 2606.22748 · Walsh et al.
Walsh et al., “AI Fiction in the Wild”. OpenAI’s own estimate for fiction prompts alone is 1.4 %, without role-play.
23

===== SLIDE 24 =====
One reader, three days
She kept the story, and changed it.
The same prompt, three times over nine days. Green is what she added, red is what she struck out.
A magical scarf. School changed to Fresno. A father brought back, then a killer revealed.
This is what revision looks like when the writer is also the reader, and the machine does the pages.
Walsh et al., Fig. 1, arXiv 2606.22748.
24

===== SLIDE 25 =====
The same dataset, one level down
Every path at once.
“In all fiction, when a man is faced with alternatives he chooses one at the expense of the others. In the almost unfathomable Ts’ui Pên, he chooses — simultaneously — all of them.”
Borges, The Garden of Forking Paths , 1941
24,291 edit trees from 275,635 story prompts, all of it WildChat. Most edits change the plot; characters get the attention.
Antoniak, Benedict, Walsh & Deshmukh, COLM 2026
25

===== SLIDE 26 =====
The same measurement, drawn
Each training stage pushes the peak left.
Per-continuation variety of topic jumps. Human mean 0.104; base 0.096; SFT 0.089; DPO and RLVR 0.081. The distribution narrows at every stage, and moves away from the human one.
Li et al., Fig. 2b, EMNLP 2026.
26

===== SLIDE 27 =====
What I want to study
How much of the fan fiction is AI-written, and does the narrowing show up in the space of stories?
A proposal, not a result. The corpus is there, the embedding tools are there, and nobody has measured this.
27

===== SLIDE 28 =====
References
Everything cited, with the links.
Chakrabarty, Liu, Ginsburg & Dhillon. “Generative AI floods and dilutes the market for books.” 2026. arxiv.org/abs/2607.20349
Hamilton & Mimno. “Elias in the Lighthouse, Again?” EMNLP 2026. arxiv.org/abs/2605.26492
Li, Zhu, Wu, Bao & Evans. “Narrative Flattening.” EMNLP 2026. aclanthology.org/2026.emnlp-main.2433
Walsh et al. “AI Fiction in the Wild.” 2026. arxiv.org/abs/2606.22748
Pangram Labs. “Pangram 4 Technical Report.” 2026. arxiv.org/abs/2607.27183
The Atlantic. “Is ‘Daggermouth’ the First Bestselling AI Novel?” July 2026. theatlantic.com/technology/2026/07
The Atlantic. “America Has a Pangram Problem.” May 2026. theatlantic.com/technology/2026/05
The Guardian. “Hachette pulls horror novel Shy Girl after suspected AI use.” March 2026. theguardian.com/books/2026/mar/20
The Guardian. “Granta stops publishing short story award winners over AI controversy.” June 2026. theguardian.com/books/2026/jun/20
Associated Press. “AI controversy swirls around Trinidadian writer who won a prestigious prize.” May 2026. apnews.com
Discordia Review. “CBC Prize-winning poem and short story flag as 100% AI.” 2026. discordiareview.com
Friedman, Jane. “Early Drafts and Process Notes Prove Little to Nothing.” November 2026. janefriedman.com
Read Max. “Who is Elara Voss?” 2025. maxread.substack.com/p/who-is-elara-voss
The Verge. “The fanfiction community is at war with AI — and itself.” July 2026. theverge.com/tech/960854
Woman of Letters. “Expert judges prefer AI writing.” 2026. woman-of-letters.com
Wired. “‘I Like My Big Rat Wife’.” 2026. wired.com/story/chatbot-generated-fiction-i-like-my-big-rat-wife
The New York Times. “When A.I. Invaded ‘Heated Rivalry’ Fan Fiction.” 30 July 2026. nytimes.com/2026/07/30/technology
404 Media. “Chatbots Keep Telling Stories About Lighthouse Keeper ‘Elias Thorne’.” 2026. 404media.co
The New York Times. “Hachette pulls horror novel Shy Girl .” 19 March 2026. nytimes.com/2026/03/19/books
Images: public domain or CC0; credits in IMAGES.md.
28
