#!/usr/bin/env python3
"""Build data/ngrams/1grams_<language>.csv from hermitdave/FrequencyWords.

Source: https://github.com/hermitdave/FrequencyWords (OpenSubtitles 2018)
Data license: CC BY-SA 4.0. Changes made: tokens that are not words in the
language's script are dropped, Russian words are filtered out of Ukrainian, spellings are Unicode-normalized, the list is cut
to the top 10,000 words, and cumulative share is added.
"""
import csv
import re
import unicodedata
import urllib.request
from collections import Counter
from pathlib import Path
from statistics import median

COMMIT = "525f9b560de45753a5ea01069454e72e9aa541c6"
URL = "https://raw.githubusercontent.com/hermitdave/FrequencyWords/{}/content/2018/{}/{}_full.txt"
TOP = 10_000
OUT = Path(__file__).resolve().parent.parent / "data" / "ngrams"

LANGUAGES = {
    "arabic": ("ar", "ARABIC"),
    "dutch": ("nl", "LATIN"),
    "korean": ("ko", "HANGUL"),
    "polish": ("pl", "LATIN"),
    "portuguese": ("pt", "LATIN"),
    "turkish": ("tr", "LATIN"),
    "ukrainian": ("uk", "CYRILLIC"),
}
# Letters that exist in Russian but not in Ukrainian.
NOT_UKRAINIAN = re.compile("[ыэъё]")
# Common Russian words that Ukrainian does not use. The Ukrainian subtitles contain
# Russian lines, and these show how many.
RUSSIAN_MARKERS = ["что", "как", "меня", "если", "есть", "только", "когда", "они", "нет", "сейчас", "почему", "хорошо"]
# Ratio of actual to leak-explained count: checked Russian-only words score up to 1.2,
# words valid in Ukrainian 1.4 or more.
LEAK_MARGIN = 1.3


def normalize(word):
    # Lowercasing Turkish "İ" leaves a stray combining dot after the "i".
    return unicodedata.normalize("NFC", word.replace("i\u0307", "i")).replace("\u2019", "'")


def is_word(word, language, script):
    if language == "ukrainian" and NOT_UKRAINIAN.search(word):
        return False
    letters = [c for c in word if c not in "'-"]
    return (
        bool(letters)
        and word[0] not in "'-"
        and word[-1] not in "'-"
        and unicodedata.category(letters[0]).startswith("L")
        and all(
            unicodedata.category(c) == "Mn"
            or (unicodedata.category(c).startswith("L") and unicodedata.name(c, "").startswith(script))
            for c in letters
        )
    )


def fetch_counts(language, code, script):
    with urllib.request.urlopen(URL.format(COMMIT, code, code), timeout=120) as response:
        lines = response.read().decode("utf-8").splitlines()
    counts = Counter()
    for line in lines:
        word, _, count = line.rpartition(" ")
        word = normalize(word)
        if is_word(word, language, script):
            counts[word] += int(count)
    return counts


def drop_russian(counts):
    """Drop words the leaked Russian text explains; subtract the leak from the rest."""
    russian = fetch_counts("russian", "ru", "CYRILLIC")
    leak = median(counts[w] / russian[w] for w in RUSSIAN_MARKERS)
    return Counter({
        w: round(n - leak * russian[w])
        for w, n in counts.items()
        if n > LEAK_MARGIN * leak * russian[w]
    })


def main():
    for language, (code, script) in LANGUAGES.items():
        counts = fetch_counts(language, code, script)
        if language == "ukrainian":
            counts = drop_russian(counts)
        total = sum(counts.values())
        top = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:TOP]
        running = 0
        with open(OUT / f"1grams_{language}.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["ngram", "freq", "cumshare"])
            for word, count in top:
                running += count
                writer.writerow([word, count, round(running / total, 3)])
        print(f"{language}: {len(top)} words, last count {top[-1][1]}, top: {' '.join(w for w, _ in top[:15])}")


if __name__ == "__main__":
    main()
