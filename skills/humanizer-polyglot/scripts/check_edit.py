#!/usr/bin/env python3
"""Compare a text before and after editing.

    python3 check_edit.py --lang pt-pt BEFORE.md AFTER.md
    python3 check_edit.py --lang en BEFORE_DIR AFTER_DIR    # pairs files by name

Lists numbers, and words of quantity, frequency or certainty, that were lost or
added, and thanks or apologies that disappeared. For pt-pt it also runs check_portuguese.py; add --norm pre or --norm ao.
It never edits. A finding is a question: restore the word, or be sure that the
meaning is the same. No dependencies. Exit code 1 means findings.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_portuguese  # noqa: E402

PT = """quase sempre|quase nunca|quase todos|quase todas|muitas vezes|às vezes|por vezes|de vez em quando|raramente|sempre|nunca|jamais
normalmente|geralmente|em geral|habitualmente|frequentemente|costuma|costumam|toda semana|todas as semanas|todos os dias|todo dia|cada vez mais|cada vez menos
a maioria|a maior parte|boa parte|grande parte|parte enorme|alguns|algumas|vários|várias|muitos|muitas|poucos|poucas|todos|todas|apenas|só|somente|pelo menos|no máximo|até|cerca de|quase
pode|podem|poderá|poderia|deve|devem|deverá|talvez|provavelmente|possivelmente|certamente|parece|parecem|principalmente|sobretudo|em especial"""
WORDS = {
    "pt-pt": PT,
    "pt-br": PT,
    "en": """almost always|almost never|often|sometimes|rarely|seldom|usually|always|never|generally|typically|frequently|more and more|every week|every day
most|many|some|several|few|all|nearly|almost|about|around|only|just|at least|at most|up to
can|could|may|might|must|should|probably|perhaps|maybe|likely|possibly|certainly|seems|seem|appears|mainly|especially""",
    "es": """casi siempre|casi nunca|muchas veces|a veces|a menudo|rara vez|siempre|nunca|normalmente|generalmente|suele|suelen|cada vez más|cada semana|todos los días
la mayoría|gran parte|buena parte|algunos|algunas|varios|varias|muchos|muchas|pocos|pocas|todos|todas|solo|sólo|apenas|al menos|como máximo|hasta|unos|casi
puede|pueden|podría|debe|deben|quizá|quizás|tal vez|probablemente|seguramente|parece|principalmente|sobre todo""",
    "fr": """presque toujours|presque jamais|souvent|parfois|rarement|toujours|jamais|généralement|en général|d'habitude|de plus en plus|chaque semaine|tous les jours
la plupart|la majorité|une grande partie|quelques|plusieurs|beaucoup|peu|tous|toutes|seulement|uniquement|au moins|au plus|jusqu'à|environ|presque
peut|peuvent|pourrait|doit|doivent|peut-être|probablement|sans doute|certainement|semble|surtout|principalement""",
    "de": """fast immer|fast nie|oft|häufig|manchmal|selten|immer|nie|niemals|meistens|meist|in der Regel|normalerweise|immer mehr|jede Woche|jeden Tag
die meisten|viele|einige|mehrere|wenige|alle|nur|lediglich|mindestens|höchstens|bis zu|etwa|rund|fast
kann|können|könnte|muss|müssen|soll|sollte|darf|vielleicht|wahrscheinlich|möglicherweise|sicher|scheint|vor allem|besonders""",
    "it": """quasi sempre|quasi mai|spesso|a volte|qualche volta|raramente|sempre|mai|di solito|in genere|generalmente|sempre più|ogni settimana|ogni giorno
la maggior parte|gran parte|buona parte|alcuni|alcune|diversi|diverse|molti|molte|pochi|poche|tutti|tutte|solo|soltanto|almeno|al massimo|fino a|circa|quasi
può|possono|potrebbe|deve|devono|forse|probabilmente|sicuramente|sembra|soprattutto|principalmente""",
}
# A courtesy is reported only when the edit removes every one of its kind.
COURTESY = {
    "pt-pt": {"thanks": r"obrigad\w+|agradec\w+|gratidão", "apology": r"desculp\w+|lament\w+"},
    "en": {"thanks": r"thank\w*|grateful|appreciate\w*", "apology": r"sorry|apolog\w+"},
    "es": {"thanks": r"gracias|agrade\w+", "apology": r"disculp\w+|perd[oó]n\w*|lament\w+|sentimos|siento"},
    "fr": {"thanks": r"merci\w*|remerci\w+", "apology": r"désolé\w*|excus\w+|regrett\w+|pardon"},
    "de": {"thanks": r"dank\w*|bedank\w+", "apology": r"entschuldig\w+|tut (?:mir|uns) leid|bedauer\w+"},
    "it": {"thanks": r"grazie|ringrazi\w+", "apology": r"scus\w+|dispiac\w+"},
}
COURTESY["pt-br"] = COURTESY["pt-pt"]
NUMBER = re.compile(r"\d+(?:[.,:]\d+)*")


def terms(text, lang):
    """Count the listed words, longest first so 'quase sempre' isn't also 'sempre'."""
    items = sorted((w.strip() for w in WORDS[lang].replace("\n", "|").split("|") if w.strip()), key=len, reverse=True)
    rx = re.compile(r"(?<![\w-])(?:" + "|".join(re.escape(w) for w in items) + r")(?![\w-])", re.I)
    return Counter(m.group().lower() for m in rx.finditer(text.replace("’", "'")))


def compare(before, after, lang):
    """Return (kind, item, count) tuples; kind is lost or added."""
    out = []
    for a, b in (
        (Counter(NUMBER.findall(before)), Counter(NUMBER.findall(after))),
        (terms(before, lang), terms(after, lang)),
    ):
        out += [("lost", w, n) for w, n in sorted((a - b).items())]
        out += [("added", w, n) for w, n in sorted((b - a).items())]
    for name, pattern in COURTESY[lang].items():
        rx = re.compile(rf"(?<!\w)(?:{pattern})", re.I)
        if rx.search(before) and not rx.search(after):
            out.append(("lost", f"every {name}", 1))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--lang", required=True, choices=sorted(WORDS))
    parser.add_argument("--norm", choices=("pre", "ao"))
    args = parser.parse_args()
    if args.before.is_dir():
        pairs = [(p, args.after / p.name) for p in sorted(args.before.iterdir()) if p.is_file()]
    else:
        pairs = [(args.before, args.after)]
    total = 0
    for old, new in pairs:
        if not new.is_file():
            print(f"{old.name}: no edited file")
            total += 1
            continue
        before, after = old.read_text(encoding="utf-8"), new.read_text(encoding="utf-8")
        lines = []
        if before.strip() != after.strip():
            found = compare(before, after, args.lang)
            for kind in ("added", "lost"):
                words = [w + (f" x{n}" if n > 1 else "") for k, w, n in found if k == kind]
                if words:
                    lines.append(f"  {kind}: {', '.join(words)}")
                    total += len(words)
        if args.lang == "pt-pt":
            for number, kind, word, hint in sorted(set(check_portuguese.check(after, args.norm))):
                lines.append(f"  line {number}: {word} ({kind} form)" + (f" -> {hint}" if hint else ""))
                total += 1
        if lines:
            print(old.name)
            print("\n".join(lines))
    print(f"{len(pairs)} text(s), {total} finding(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
