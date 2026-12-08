# Images

Every file in `assets/` is public domain or CC0. Nothing here is a photograph of a real page
lifted from a copyrighted edition: each is a scan of an out-of-copyright plate or painting,
colorised to the deck's ink so that a Turner mezzotint, a Diderot engraving and a Reynolds
portrait read as one family.

The scripts that produced them are in `sourcing/` (`find.py`, `download.py`, `make_assets.py`).
`provenance.json` is the record the build wrote; this file is the readable version of it.

## What is on which slide

| file | slide | what it does | licence |
|---|---|---|---|
| `silhouette-inverse.png` | 1, title | an anonymous sitter, cut from paper, mounted on the dark wall | CC0 |
| `chatterton.jpg` | 12, part two divider | Wallis's *Death of Chatterton*, full bleed, veiled | PD |
| `johnson.png` | 20 | the cameo on the "proof by object" card | PD |
| `malone.png` | 20 | the cameo on the "proof by pattern" card | PD |
| `imprimerie.png` | 5, part one divider | Diderot's type case: the shop that produced the flood | CC0 |
| `silhouette.png` | 37 | physiognomy: character read off an outline | CC0 |
| `micrographia.png` | 41, part six divider | Hooke's instrument, promising to show what the eye cannot | PD |
| `lighthouse.png` | 25 | Bell Rock after Turner: the story the models keep telling | PD |
| `manicule-right.png` | — | printer's fist; kept for a discussion slide, not placed in this cut | PD (from the course sticker set) |
| `macpherson.png` | — | Romney's Macpherson; built, not placed | PD |

## Credits

| asset | work | maker | source |
|---|---|---|---|
| `silhouette`, `silhouette-inverse` | Silhouette portrait of A. Voorduin, oval, with ribbon | anonymous, 18th century; Rijksmuseum print room RP-P-1907-2657 | [Commons](https://commons.wikimedia.org/wiki/File:Silhouetportret_van_A._Voorduin,_RP-P-1907-2657.jpg) |
| `chatterton` | *The Death of Chatterton* | Henry Wallis, 1856 | [Commons](https://commons.wikimedia.org/wiki/File:Henry_Wallis_-_Chatterton_-_Google_Art_Project.jpg) |
| `johnson` | Samuel Johnson | after Joshua Reynolds | [Commons](https://commons.wikimedia.org/wiki/File:Samuel_Johnson_by_Joshua_Reynolds.jpg) |
| `malone` | Edmond Malone | after Sir Joshua Reynolds | [Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Edmond_Malone.webp) |
| `macpherson` | James Macpherson | George Romney | [Commons](https://commons.wikimedia.org/wiki/File:James_Macpherson_by_George_Romney.jpg) |
| `imprimerie` | Plate 1, "Imprimerie en Lettres, L'Opération de la casse" | Goussier, for Diderot and d'Alembert, *Encyclopédie* | [Commons](https://commons.wikimedia.org/wiki/File:Planche_de_l%E2%80%99Encyclop%C3%A9die_de_Diderot_et_d%E2%80%99Alembert._Pl._1._Imprimerie_en_Lettres,_L%E2%80%99Op%C3%A9ration_de_la_casse,_G.33153.jpg) |
| `micrographia` | *Micrographia*, Scheme 6 | Robert Hooke, 1665 | [Commons](https://commons.wikimedia.org/wiki/File:Micrographia_Schem_6.png) |
| `lighthouse` | Bell Rock light house during a storm from the North East | drawn by J. M. W. Turner, engraved by J. Horsburgh | [Commons](https://commons.wikimedia.org/wiki/File:Bell_Rock_light_house_during_a_storm_from_the_North_East_-_drawn_by_J.M._W._Turner,_R.A.;_engraved_by_J._Horsburgh._LCCN2005688383.jpg) |
| `manicule-right` | printer's fist, shaded cuff | American Type Founders ornament, vector trace | [Commons](https://commons.wikimedia.org/wiki/File:ATF_shaded_index_pointing_right.svg) |

## The treatment, in two devices

**Plate.** A scan of a print, duotoned to ink on paper, cropped, and given a hairline border.
Everything outside the border is transparent, so it mounts on any background. Used for the
Encyclopédie plate, Hooke, the silhouette, the portraits (oval crops, all at one aspect ratio)
and the Turner.

**Cutout.** Ink with the paper removed, so the drawing floats. The library keeps one, the
manicule. The silhouette was going to be the second; on a dark wall a floating white profile
read as a hole, so it became a mounted plate instead. That is the honest account: the cutout is
used where the object has no rectangle of its own.

**Full bleed.** One image only, the Chatterton, behind the part one divider, with a horizontal
gradient so the text side stays legible. It is the only photograph-as-atmosphere in the deck.

## Rules for adding one

1. Source from Wikimedia Commons, the Rijksmuseum, the Met, or Old Book Illustrations. Read the
   licence from the file's own metadata, never from a blog that used it.
2. Public domain or CC0 only. If a good image is merely CC BY, either credit it on the slide or
   leave it out; do not quietly call it public domain.
3. Prefer line engraving to tonal painting. A painting survives the duotone as an oval cameo; it
   does not survive as a cutout.
4. Re-run `python3 sourcing/make_assets.py`, then look at the PNG on the deck's own paper or ink
   before placing it. The contact sheet in `sourcing/` is for choosing, not for proof.
5. One exhibit per slide. If a slide needs two, it needs two slides.

## Not used, and why

- **Ossian by Abildgaard** (5789 × 6812, PD): a vast tonal painting. As a cameo it would be an
  unreadable black oval; as a background it would compete with Chatterton. Macpherson's portrait
  carries the same argument in a smaller object.
- **Eckmühl lighthouse engraving**: French, and Bell Rock is the British one.
- **Lavater's physiognomy plates**: the idea is right but the plates are crowded with lettered
  heads; the silhouette states it in one shape.
