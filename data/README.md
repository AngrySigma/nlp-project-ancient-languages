# Can we build an ENHG fencing dataset?

See the [expanded data card](expanded.md) for ReF, Anselm, Bullinger and the four review collections.

See the [Phase 1 data card](phase1.md) for the frozen Meyer splits, RIDGES preparation and reproduction commands.

**Yes for a pilot. The paired commentary experiment is still conditional.** I inspected the actual Wiktenauer tables and source credits on 21 December 2026. [candidates.csv](candidates.csv) is a locator index. It contains no manuscript text, translations or expert judgments.

| Longsword section | German transcription | English comparator | Rows with both cells ≥50 letters |
|---|---|---|---:|
| [Ringeck](https://www.wiktenauer.com/index.php?title=Sigmund_ain_Ringeck&oldid=166314) | Augsburg, 1553, Werner Ueberschär | Christian Trosclair, 2015 column | 16 of 121 |
| [Pseudo-Peter von Danzig](https://www.wiktenauer.com/index.php?title=Pseudo-Peter_von_Danzig&oldid=168409) | Kraków, 1535–40, Michael Chidester | Cory Winslow | 119 of 136 |

The 135 rows vary in length and include fragments. The threshold filters empty cells, short placeholders and some genuine short passages. It does not test alignment. Both English translators drew on multiple manuscript versions. A difference may reflect another witness. Do not mark model outputs wrong solely because they differ from the English column. These two witnesses are sixteenth-century members of a related tradition and cannot represent all ENHG.

## Four leads for the first joint review

I compared the opening German wording of these rows. The number in each link is the section row, not a folio. Record actual folios and read adjacent rows before segmenting. Even similar verse openings contain wording changes.

| Topic | Augsburg | Kraków | Check |
|---|---|---|---|
| Turning the cut | [105](https://www.wiktenauer.com/index.php?oldid=166314#LSAugsburg105) | [121](https://www.wiktenauer.com/index.php?oldid=168409#LSKrakow121) | Closest opening match. Mark where verse ends and commentary starts. |
| Two hangings | [106](https://www.wiktenauer.com/index.php?oldid=166314#LSAugsburg106) | [123](https://www.wiktenauer.com/index.php?oldid=168409#LSKrakow123) | Check different wording about the starting position before interpreting the glosses. |
| Sprechfenster | [107](https://www.wiktenauer.com/index.php?oldid=166314#LSAugsburg107) | [124](https://www.wiktenauer.com/index.php?oldid=168409#LSKrakow124) | Check the variant opening and how far the commentary continues. |
| Closing teaching on hangings and windings | [116](https://www.wiktenauer.com/index.php?oldid=166314#LSAugsburg116) | [127](https://www.wiktenauer.com/index.php?oldid=168409#LSKrakow127) | Separate heading, verse and explanation. Check continuation rows. |

Start with 105/121. Independently mark the shared verse, variant words and technical details introduced by each gloss. Have an ENHG reader translate each witness into English before consulting the composite translation. Have the fencing researcher flag disputed readings. For each claim record the supporting words, source layer, whether it is supported, contradicted or unspecified, and disagreements. Keep related passages together in any future split.

Proceed with a controlled gloss comparison only where the underlying wording supports the same question and the commentaries add distinguishable information. Otherwise use a passage with and without its own gloss. If only a few independent comparisons survive, report case studies. The proposed 60-passage benchmark and six independent matched groups remain unverified.

## Rights and reproduction

The [Wiktenauer license templates](https://www.wiktenauer.com/wiki/Wiktenauer:License_Templates) identify the badges used in these tables as CC BY-NC-SA 4.0 for the selected transcription and translation credits. Review [the terms](https://creativecommons.org/licenses/by-nc-sa/4.0/) and [site policy](https://www.wiktenauer.com/wiki/Wiktenauer:Copyright_Policy) before distributing text. Preserve attribution, identify modifications, respect noncommercial and share-alike requirements and check illustrations separately. Other columns have different terms. For example, [MS 3227a](https://www.wiktenauer.com/wiki/Pseudo-Hans_Doebringer) includes a transcription marked copyrighted. It was excluded. The [Schaydelhaw comparison](https://www.wiktenauer.com/wiki/Case_Study%3ASchaydelhaw) displays English and images, so it alone cannot supply the two ENHG inputs.

Save the two linked revision HTML pages as Sigmund_ain_Ringeck.html and Pseudo-Peter_von_Danzig.html in a local directory. Run from the repository root with Python 3.9 or later.

```sh
python3 data/inventory.py /path/to/pages > /tmp/inventory.csv
diff -u data/candidates.csv /tmp/inventory.csv
```

The script matches column IDs by row suffix, skips small-print and superscript markup and counts alphabetic characters. A historical revision may render with changed templates. Inspect differences before replacing the index.
