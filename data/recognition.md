# Goliath handwriting recognition pilot

**Feasible for a first test.** Start by asking how accurately a model can transcribe visible ENHG from an unseen page and whether it preserves technical vocabulary. Keep image cleanup, transcription, reconstruction of missing text and English interpretation as separate steps.

## Data checked on 21 December 2026

The [folio inventory](goliath-folios.csv) joins the LSKrakow table cells in [Pseudo-Peter von Danzig revision 168409](https://www.wiktenauer.com/index.php?oldid=168409) to the [Goliath index revision 168707](https://www.wiktenauer.com/index.php?oldid=168707). Extract the unique three-digit folio plus r or v from each linked Page name, then read the corresponding prp-pagequality number in the index. The 95 unique sides include 92 with status 3 (proofread) and three with status 0, excluded pending inspection. A side can span multiple table rows. The CSV lists page links, not downloaded scans or validated line labels.

I downloaded and visually checked [57r](https://www.wiktenauer.com/wiki/File:MS_Germ.Quart.2020_057r.jpg), a 2297 × 2601 JPEG. The [transcription](https://www.wiktenauer.com/wiki/Page:MS_Germ.Quart.2020_057r.jpg) matches the opening heading and verse. It is marked proofread, awaiting validation. The manuscript puts the verse on one physical line where the edition inserts a break. The large decorated initial extends across several lines. Page-level transcription is a realistic starting point. Training a line recognizer requires manual alignment. Only this scan was visually checked.

## First experiment

1. Inspect ten proofread sides across the section. Include headings, decorated initials and ordinary prose. Record hand, scan quality, layout and any damage. Check the reuse terms for each scan and transcription separately before packaging or external processing. The section credits identify Michael Chidester's Kraków transcription as CC BY-NC-SA 4.0. The scan record alone did not establish blanket reuse rights.
2. Agree on rules for abbreviation expansion, spelling, punctuation and line endings. Correct the references against the images independently of model output. Mark illegible spans explicitly. Use two development sides to settle conventions and freeze eight for evaluation. Keep related passages together.
3. Run a fixed handwriting recognizer or vision model without supplying the transcription. Compare the full page with a manually cropped text block using the same model. Report character edit distance divided by reference character count, both before and after whitespace normalization. Separately count technical terms correctly recovered and lines omitted. Inspect errors with the fencing researcher.
4. Only consider restoration if inspection reveals enough damaged text. Evaluate synthetic masks against known letters separately from genuine gaps. Treat proposed readings of genuine gaps as hypotheses with source evidence. A second manuscript is needed to test transfer to another hand.
