# dictionary-ur

Urdu spelling dictionary (hunspell format) for Kotoshu.

## Source

Compiled from the English Wiktionary's Urdu language entries through the
kaikki.org machine-readable extract. Headwords and the inflected forms
listed on Urdu entries are included when they are single tokens written in
the Arabic script. The package contains no data from any other source.

The word list is a derivative of Wiktionary content and is released under
the Wiktionary content license, Creative Commons
Attribution-ShareAlike 4.0 (CC BY-SA 4.0). See the `license` file.

## Shape

Flat word list: one word per line, no affix flags, no frequency or
annotation fields. `index.aff` carries the character set and the suggestion
alphabet only.

## Rebuild

`scripts/build_ur_wiktionary.py` regenerates `index.dic` from a fresh
kaikki.org dump.
