#!/usr/bin/env python3
"""Build the Urdu spelling dictionary (ur/) from the Wiktionary Urdu dump.

Input: the kaikki.org machine-readable extract of the English Wiktionary's
Urdu language entries (https://kaikki.org/dictionary/Urdu/). Every headword
and every inflected form listed on an Urdu entry is a candidate; a candidate
is kept when it is a single token written entirely in the Arabic script and
carries no formatting characters (tatweel, ZWJ/ZWNJ, Quranic annotation).

The output is a flat hunspell dictionary: one word per line, no affix flags,
no frequency or annotation fields. It contains no CLE data.

    python3 build_ur_wiktionary.py --kaikki kaikki-ur.jsonl --out ur
"""
from __future__ import annotations

import argparse
import json
import re

ARABIC = re.compile(r"^[؀-ۿݐ-ݿࢠ-ࣿ]+$")
EXCLUDE = re.compile(r"[ـٰۖ-ۭ​-‏‪-‮⁠-⁯﻿]")
MAX_LEN = 30

README = """# dictionary-ur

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
"""

LICENSE = """The dictionary package scaffolding is released under BSD-3-Clause.

The word list (index.dic) is derived from the English Wiktionary (Urdu
language entries) via the kaikki.org machine-readable extract and is released
under the Wiktionary content license, Creative Commons Attribution-ShareAlike
4.0 International (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).
Attribution: Wiktionary contributors, https://en.wiktionary.org/.
See https://en.wiktionary.org/wiki/Wiktionary:Copyrights.
"""

PACKAGE = {
    "name": "dictionary-ur",
    "version": "2.0.0",
    "description": "Urdu spelling dictionary (Wiktionary-derived)",
    "license": "CC-BY-SA-4.0 AND BSD-3-Clause",
    "source": "https://kaikki.org/dictionary/Urdu/",
    "keywords": ["dictionary", "ur", "hunspell", "myspell", "spelling", "urdu"],
    "type": "module",
    "files": ["index.aff", "index.dic"],
}

AFF = "SET UTF-8\nTRY شسیبتنمروـلعهدگکپجوژچپحخهزذطظءآ\nMAXNGRAMSUGS 10\n"


def keep(word: str) -> bool:
    word = word.strip()
    if not word or len(word) > MAX_LEN:
        return False
    if not ARABIC.match(word) or EXCLUDE.search(word):
        return False
    return True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kaikki", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    words: set[str] = set()
    entries = 0
    with open(args.kaikki, encoding="utf-8") as fh:
        for line in fh:
            entries += 1
            e = json.loads(line)
            if e.get("lang_code") != "ur":
                continue
            if keep(e.get("word", "")):
                words.add(e["word"].strip())
            for f in e.get("forms", []) or []:
                if keep(f.get("form", "")):
                    words.add(f["form"].strip())

    with open(f"{args.out}/index.dic", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{len(words)}\n")
        fh.write("\n".join(sorted(words)))
        fh.write("\n")
    with open(f"{args.out}/index.aff", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(AFF)
    with open(f"{args.out}/readme.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(README)
    with open(f"{args.out}/license", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LICENSE)
    with open(f"{args.out}/package.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(PACKAGE, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"entries={entries} words={len(words)}")


if __name__ == "__main__":
    main()
