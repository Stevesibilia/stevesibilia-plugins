#!/usr/bin/env python3
"""Controlla un documento d'avventura scritto con uno dei profili di enhanced-avventure-rpg.

Uso: python3 controlla.py avventura.md [--profilo classico|open-world|a-braccio]

Senza --profilo lo riconosce dalle sezioni: «## Luoghi» è open-world; «## Scene» con
una tabella «## Indizi» compilata è classico; tutto il resto è a-braccio.

Gli errori violano il modello e vanno corretti; gli avvisi segnalano scelte da
rivedere. Esce con 1 se c'è almeno un errore.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED = [
    "La vicenda in breve",
    "A colpo d'occhio",
    "Da non perdere stasera",
    "Orologio",
    "Verità del mondo",
    "Inizio forte",
    "Mappa delle scene",
    "Scene",
    "Indizi",
    "PNG",
    "Appendice",
]
OPTIONAL = ["Antefatto", "Schede", "Prima della sessione"]
SCENE_FIELDS = [
    ("**Da non perdere qui**", "Da non perdere qui"),
    ("**Cosa succede da sé**", "Cosa succede da sé"),
    ("**Se deragliano:**", "Se deragliano"),
]
PREAMBLE_WORDS = 700
SYNOPSIS_WORDS = (300, 600)
GLOBAL_REMINDERS = 5

NO_READ_ALOUD = "manca il testo da leggere («> [!leggi]»)"
PROFILES = ("classico", "open-world", "a-braccio")
READ_ALOUD_WORDS = (40, 95)
INSIGHT_WORDS = 40
# «Sfide» is the Not the End name; «Schede» is the sheet section of the other templates.
CHALLENGE_SECTIONS = ("Sfide", "Schede")

# Not the End: the number of negative tokens (b) that goes with each word.
DIFFICULTY = [
    (r"quasi impossibil[ei]", 6),
    (r"difficilissim[oaie]", 5),
    (r"difficil[ei]", 4),
    (r"normal[ei]", 3),
    (r"facilissim[oaie]", 1),
    (r"facil[ei]", 2),
]
DANGER = {"per niente": None, "poco": 4, "abbastanza": 3, "molto": 2, "moltissimo": 1, "estremamente": 1}

COLUMN_MARK = re.compile(r"\s*\{(?:principale|laterale)\}\s*$")
INSIGHT_FIELD = re.compile(r"\*\*Approfondimenti:?\*\*:?(.*)$")
# A bold label that opens a field: alone on its line, or closed by a colon.
FIELD = re.compile(r"\*\*[^*]+(?::\*\*|\*\*:|\*\*\s*(?:\{\w+\}\s*)?$)")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def bare(title: str) -> str:
    """A heading or a label without Promptbook's column mark."""
    return COLUMN_MARK.sub("", title).strip()


def is_named(title: str, name: str) -> bool:
    title = bare(title)
    return title == name or title.startswith((name + ":", name + " "))


def section_name(title: str) -> str | None:
    return next((name for name in REQUIRED + OPTIONAL if is_named(title, name)), None)


def heads_of(lines: list[str], start: int, end: int, mark: str) -> list[tuple[str, int, int]]:
    """The headings that open with mark in a range, as (title, start, end)."""
    found = [i for i in range(start, end) if lines[i].startswith(mark)]
    return [
        (bare(lines[i][len(mark):]), i, found[n + 1] if n + 1 < len(found) else end)
        for n, i in enumerate(found)
    ]


def split_sections(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Map each known H2 section to its (start, end) line range."""
    out = {}
    for title, start, end in heads_of(lines, 0, len(lines), "## "):
        name = section_name(title)
        if name:
            out[name] = (start, end)
    return out


def find_section(lines: list[str], name: str) -> tuple[int, int] | None:
    """The first H2 section with this name, in or out of the classic template."""
    for title, start, end in heads_of(lines, 0, len(lines), "## "):
        if is_named(title, name):
            return start, end
    return None


def has_clue_rows(lines: list[str]) -> bool:
    span = find_section(lines, "Indizi")
    return bool(span) and any(re.match(r"\s*\|\s*I\d+\s*\|", line) for line in lines[span[0]:span[1]])


def detect_profile(lines: list[str]) -> str:
    if find_section(lines, "Luoghi"):
        return "open-world"
    if find_section(lines, "Scene") and has_clue_rows(lines):
        return "classico"
    return "a-braccio"


def system_of(lines: list[str]) -> str:
    """The game system, from the YAML front matter or from the old bold header."""
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            match = re.match(r"sistema:(.*)$", line)
            if match:
                return re.sub(r"\s#.*$", "", match.group(1)).strip().strip("\"'").strip()
    for line in lines:
        if line.startswith("## "):
            break
        match = re.search(r"\*\*Sistema:\*\*([^·]*)", line)
        if match:
            return match.group(1).strip()
    return ""


def quotes_in(lines: list[str]) -> list[tuple[str, str]]:
    """The blockquotes, as (callout type, text). A plain quote has type ""."""
    out: list[tuple[str, str]] = []
    block: list[str] = []
    for line in [*lines, ""]:
        if line.startswith(">"):
            block.append(line[1:].strip())
            continue
        if block:
            callout = re.match(r"\[!([^\]|]+)[^\]]*\]\s*(.*)$", block[0])
            kind = callout.group(1).strip().lower() if callout else ""
            body = block[1:] if callout else block
            out.append((kind, " ".join(part for part in body if part)))
            block = []
    return out


def without_comments(lines: list[str]) -> list[str]:
    """The same lines with HTML comments blanked, so that line numbers hold."""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), "\n".join(lines), flags=re.S)
    return text.split("\n")


def check(path: Path, profile: str | None = None) -> tuple[str, Report]:
    """Check a document; answers the profile used, detected when not given."""
    report = Report()
    lines = path.read_text(encoding="utf-8").splitlines()
    profile = profile or detect_profile(lines)
    if profile == "classico":
        check_classic(lines, report)
    else:
        check_common(lines, report)
        check_light(lines, report, npcs_required=profile == "open-world")
        check_challenges(lines, report)
        if profile == "open-world":
            check_open_world(lines, report)
        if "not the end" in system_of(lines).lower():
            check_not_the_end(without_comments(lines), report)
    return profile, report


def check_common(lines: list[str], report: Report) -> None:
    """What holds for every profile: dashes, blank lines, visual: and mood:."""
    # Forbidden dashes, per scrittura-italiana.
    for i, line in enumerate(lines):
        for dash in ("—", "–"):
            if dash in line:
                report.error(f"riga {i + 1}: trattino «{dash}» vietato: {line.strip()[:70]}")

    # A bold or italic field must start its own paragraph: without a blank line
    # before it, Markdown renderers merge it into the previous line.
    in_comment = False
    for i, line in enumerate(lines):
        if "<!--" in line:
            in_comment = "-->" not in line
            continue
        if in_comment:
            in_comment = "-->" not in line
            continue
        previous = lines[i - 1].strip() if i else ""
        if re.match(r"(\*\*|_|\*[^\s*])", line) and previous and not previous.startswith("#"):
            report.error(f"riga {i + 1}: manca una riga vuota prima di «{line.strip()[:40]}»: "
                         "si attacca alla riga precedente")

    # visual:/mood: belong to the appendix only.
    appendix_start = (find_section(lines, "Appendice") or (len(lines), len(lines)))[0]
    for i, line in enumerate(lines[:appendix_start]):
        if re.match(r"\s*(visual|mood):", line):
            report.error(f"riga {i + 1}: «{line.split(':')[0].strip()}:» fuori dall'appendice")

    check_insights(without_comments(lines), report)


def check_insights(lines: list[str], report: Report) -> None:
    """An «Approfondimenti» field is a full paragraph. Callouts inside it do not count."""
    title = ""
    for i, line in enumerate(lines):
        if line.startswith("#"):
            title = bare(line.lstrip("#").strip())
        field = INSIGHT_FIELD.match(line)
        if not field:
            continue
        body = [bare(field.group(1))]
        for following in lines[i + 1:]:
            if following.startswith("#") or FIELD.match(following):
                break
            if not following.startswith(">"):
                body.append(following)
        words = len(" ".join(body).split())
        if words < INSIGHT_WORDS:
            report.warn(f"«{title}»: «Approfondimenti» ha {words} parole (almeno {INSIGHT_WORDS})")


def check_challenges(lines: list[str], report: Report) -> None:
    """A challenge has its read-aloud text, in the shapes without scenes."""
    text = without_comments(lines)
    for name in CHALLENGE_SECTIONS:
        span = find_section(lines, name)
        for title, start, end in heads_of(text, span[0] + 1, span[1], "### ") if span else []:
            if not read_aloud_in(text[start + 1:end]):
                report.warn(f"sfida «{title}»: {NO_READ_ALOUD}")


def check_light(lines: list[str], report: Report, npcs_required: bool) -> None:
    """What the two shapes without scenes need: the system and the NPCs' motives."""
    if not system_of(lines):
        report.warn("«sistema» è vuoto nell'intestazione")
    if not any(title.startswith("PNG") for title, _, _ in heads_of(lines, 0, len(lines), "## ")):
        add = report.error if npcs_required else report.warn
        add("manca una sezione il cui nome comincia con «PNG»")


def check_open_world(lines: list[str], report: Report) -> None:
    text = without_comments(lines)
    entries = {}
    for name, label in (("Luoghi", "luogo"), ("Sfide", "sfida")):
        span = find_section(lines, name)
        entries[name] = heads_of(text, span[0] + 1, span[1], "### ") if span else []
        for title, start, end in entries[name]:
            check_read_aloud_length(text[start + 1:end], f"{label} «{title}»", report)
            if name == "Luoghi" and not read_aloud_in(text[start + 1:end]):
                report.warn(f"{label} «{title}»: {NO_READ_ALOUD}")
    if not entries["Luoghi"]:
        report.error("nessun luogo «### L1. Nome» dentro «## Luoghi»")
    for title, start, end in entries["Sfide"]:
        if not any("Difficoltà e pericolo" in line for line in text[start + 1:end]):
            report.warn(f"sfida «{title}»: manca «Difficoltà e pericolo delle prove»")

    for name in ("Se nessuno interviene", "Rivelazioni"):
        if not find_section(lines, name):
            report.warn(f"manca la sezione «## {name}»")


def read_aloud_in(body: list[str]) -> list[str]:
    return [text for kind, text in quotes_in(body) if kind == "leggi"]


def check_read_aloud_length(body: list[str], where: str, report: Report) -> None:
    low, high = READ_ALOUD_WORDS
    for text in read_aloud_in(body):
        words = len(text.split())
        if not low <= words <= high:
            report.warn(f"{where}: il testo da leggere ha {words} parole (tra {low} e {high})")


def check_not_the_end(lines: list[str], report: Report) -> None:
    for word, instead in ((r"PG", "eroi"), (r"[Mm]aster", "narratore")):
        found = [str(i + 1) for i, line in enumerate(lines) if re.search(rf"\b{word}\b", line)]
        if found:
            name = "PG" if word == "PG" else "master"
            shown = ", ".join(found[:5]) + (f"… ({len(found)} in tutto)" if len(found) > 5 else "")
            report.warn(f"in Not the End scrivi «{instead}», non «{name}»: righe {shown}")

    for i, line in enumerate(lines):
        for pattern, tokens in DIFFICULTY:
            # \b keeps «difficile» out of «difficilissimo», and «facile» out of «facilissimo».
            for match in re.finditer(rf"\b({pattern})\b\**\s*\((\d+)\s*b\b", line, re.I):
                if int(match.group(2)) != tokens:
                    report.warn(f"riga {i + 1}: «{match.group(1)} ({match.group(2)} b)» non segue la scala: "
                                f"{match.group(1)} è {tokens} b")
        for match in re.finditer(r"\b(" + "|".join(DANGER) + r") (pericolos[oaie])\b\**\s*\(([^)]*)\)", line, re.I):
            number = re.search(r"(\d+)\s*b\b", match.group(3))
            tokens = DANGER[match.group(1).lower()]
            if number and int(number.group(1)) != tokens:
                right = "non ha numero" if tokens is None else f"è {tokens} b"
                name = f"{match.group(1)} {match.group(2)}"
                report.warn(f"riga {i + 1}: «{name} ({number.group(1)} b)» non segue la scala: {name} {right}")


def check_classic(lines: list[str], report: Report) -> None:
    sections = split_sections(lines)

    # Sections: present, and in the expected order.
    for i, line in enumerate(lines):
        if line.startswith("## ") and not section_name(line[3:].strip()):
            report.warn(f"riga {i + 1}: sezione fuori modello «{line[3:].strip()}»")
    missing = [name for name in REQUIRED if name not in sections]
    for name in missing:
        report.error(f"manca la sezione «## {name}»")
    present = [name for name in REQUIRED if name in sections]
    if [sections[n][0] for n in present] != sorted(sections[n][0] for n in present):
        report.error("le sezioni non seguono l'ordine del modello: " + ", ".join(
            sorted(present, key=lambda n: sections[n][0])))

    check_common(lines, report)

    # The synopsis opens the document, before everything else.
    if "La vicenda in breve" in sections:
        start, end = sections["La vicenda in breve"]
        first_h2 = next((i for i, l in enumerate(lines) if l.startswith("## ")), start)
        if first_h2 != start:
            report.error("«La vicenda in breve» deve essere la prima sezione del documento")
        words = len(re.sub(r"<!--.*?-->", "", "\n".join(lines[start + 1:end]), flags=re.S).split())
        low, high = SYNOPSIS_WORDS
        if not low <= words <= high:
            report.warn(f"«La vicenda in breve» ha {words} parole (tra {low} e {high})")

    # The first page, from the glance to the strong start, must fit one screen.
    if "Inizio forte" in sections and "A colpo d'occhio" in sections:
        start = sections["A colpo d'occhio"][0]
        words = len(" ".join(lines[start:sections["Inizio forte"][0]]).split())
        if words > PREAMBLE_WORDS:
            report.warn(f"da «A colpo d'occhio» a «Inizio forte» ci sono {words} parole (massimo {PREAMBLE_WORDS})")

    if "Da non perdere stasera" in sections:
        start, end = sections["Da non perdere stasera"]
        bullets = [l for l in lines[start + 1:end] if re.match(r"\s*- ", l)]
        if len(bullets) > GLOBAL_REMINDERS:
            report.error(f"«Da non perdere stasera» ha {len(bullets)} righe (massimo {GLOBAL_REMINDERS})")

    # Scenes: headings, fields, and agreement with the scene map.
    scenes: dict[str, str] = {}
    if "Scene" in sections:
        start, end = sections["Scene"]
        heads = [(i, bare(lines[i])) for i in range(start + 1, end) if lines[i].startswith("### ")]
        for n, (i, head) in enumerate(heads):
            match = re.match(r"### (S\d+)\. \S", head)
            if not match:
                report.error(f"riga {i + 1}: titolo di scena fuori modello, atteso «### S1. Nome»: {head}")
                continue
            stop = heads[n + 1][0] if n + 1 < len(heads) else end
            body = "\n".join(lines[i:stop])
            scenes[match.group(1)] = body
            for marker, label in SCENE_FIELDS:
                if marker not in body:
                    report.error(f"{match.group(1)}: manca «{label}»")
            if not re.search(r"^\|\s*Se i PG", body, re.M):
                report.error(f"{match.group(1)}: manca la tabella «Se i PG… | Allora…»")
            # A plain quote is read-aloud text too: documents from before the callouts.
            if not any(kind in ("", "leggi") and text for kind, text in quotes_in(lines[i:stop])):
                report.error(f"{match.group(1)}: manca il testo da leggere («> [!leggi]»)")
            written = re.findall(r"^- \*\*(I\d+)\.\*\* \S.{10,}", body, re.M)
            if "**Indizi qui" not in body:
                report.warn(f"{match.group(1)}: nessun campo «Indizi qui»")
            elif not written:
                report.error(f"{match.group(1)}: «Indizi qui» deve scrivere gli indizi per esteso "
                             "(«- **I1.** testo (R1)»), non solo il numero")
        if not scenes:
            report.error("nessuna scena «### S1. Nome» dentro «## Scene»")

    if "Mappa delle scene" in sections:
        start, end = sections["Mappa delle scene"]
        mapped = re.findall(r"^\|\s*(S\d+)\s*\|", "\n".join(lines[start:end]), re.M)
        for sid in sorted(set(mapped) - set(scenes)):
            report.error(f"la mappa elenca {sid}, che non ha una scena")
        for sid in sorted(set(scenes) - set(mapped)):
            report.error(f"{sid} non compare nella mappa delle scene")

    # Clues: at least three per revelation, each one placed in a scene.
    revelations = []
    if "A colpo d'occhio" in sections:
        start, end = sections["A colpo d'occhio"]
        revelations = re.findall(r"\*\*(R\d+)\.\*\*", "\n".join(lines[start:end]))
        if not revelations:
            report.error("«A colpo d'occhio» non elenca rivelazioni «**R1.** …»")
    clues: dict[str, tuple[list[str], list[str]]] = {}
    if "Indizi" in sections:
        start, end = sections["Indizi"]
        for line in lines[start:end]:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and re.fullmatch(r"I\d+", cells[0]) and len(cells) >= 4:
                clues[cells[0]] = (re.findall(r"R\d+", cells[2]), re.findall(r"S\d+", cells[3]))
        if not clues:
            report.error("la tabella «Indizi» non ha righe «| I1 | … | R1 | S1 | |»")
    for rid in revelations:
        linked = [cid for cid, (rids, _) in clues.items() if rid in rids]
        if len(linked) < 3:
            report.error(f"{rid} ha {len(linked)} indizi (minimo 3)")
        places = {sid for cid in linked for sid in clues[cid][1]}
        if linked and len(places) < 2:
            report.warn(f"{rid}: tutti gli indizi stanno in una sola scena")
    scene_text = "\n".join(scenes.values())
    for cid, (rids, sids) in clues.items():
        for rid in rids:
            if rid not in revelations:
                report.error(f"{cid} rimanda a {rid}, che non è fra le rivelazioni")
        for sid in sids:
            if sid not in scenes:
                report.error(f"{cid} sta in {sid}, che non esiste")
        if not re.search(rf"^- \*\*{cid}\.\*\* \S", scene_text, re.M):
            report.error(f"{cid} è nel tracker ma non è scritto per esteso in nessuna scena")
        for sid in sids:
            if sid in scenes and not re.search(rf"^- \*\*{cid}\.\*\* \S", scenes[sid], re.M):
                report.warn(f"{cid}: il tracker lo mette in {sid}, ma {sid} non lo scrive")

    # Appendix: a visual and a mood per scene.
    if "Appendice" in sections:
        start, end = sections["Appendice"]
        text = "\n".join(lines[start:end])
        for sid in scenes:
            block = re.search(rf"^### {sid}\. .*?(?=^### |\Z)", text, re.M | re.S)
            if not block:
                report.warn(f"{sid}: nessuna voce in appendice")
                continue
            for key in ("visual", "mood"):
                if not re.search(rf"^{key}:", block.group(0), re.M):
                    report.warn(f"{sid}: manca «{key}:» in appendice")


def main() -> int:
    parser = argparse.ArgumentParser(description="Controlla un documento d'avventura di enhanced-avventure-rpg.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--profilo", choices=PROFILES, help="se manca, è riconosciuto dalle sezioni")
    args = parser.parse_args()
    profile, report = check(args.file, args.profilo)
    print(f"profilo: {profile}" + ("" if args.profilo else " (riconosciuto dalle sezioni)"))
    for message in report.errors:
        print(f"errore: {message}")
    for message in report.warnings:
        print(f"avviso: {message}")
    print(f"\n{len(report.errors)} errori, {len(report.warnings)} avvisi")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
