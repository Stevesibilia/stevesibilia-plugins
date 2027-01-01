"""Tests for the check script of enhanced-avventure-rpg.

Run from the repository root: python3 -m unittest discover -s tests
"""

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "plugins/rpg-prep/skills/enhanced-avventure-rpg"
SCRIPT = SKILL / "scripts/controlla.py"
CLASSIC = SKILL / "references/esempio-classico.md"
OPEN_WORLD = SKILL / "references/esempio-open-world.md"

spec = importlib.util.spec_from_file_location("controlla", SCRIPT)
controlla = importlib.util.module_from_spec(spec)
spec.loader.exec_module(controlla)

READ_ALOUD = "> [!leggi]\n> " + " ".join(["pioggia"] * 50)


def open_world(test="Entrare è difficile (4 b).", system="Not the End", place="### L1. Il molo", extra=""):
    """A small invented open-world document that passes every check."""
    return f"""---
titolo: Prova
sistema: {system}
---

## PNG: moventi e scopi

| PNG | Vuole | Teme | Che cosa farà |
| --- | ----- | ---- | ------------- |
| Ada | oro   | buio | scava         |

## Se nessuno interviene

Ada scava.

## Rivelazioni e colpi di scena

Il pozzo è vuoto.

## Luoghi

{place}

{READ_ALOUD}

{extra}

## Sfide

### Ada

{READ_ALOUD}

**Difficoltà e pericolo delle prove**

- {test}
"""


class CheckTest(unittest.TestCase):
    def check(self, text, profile=None):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "avventura.md"
            path.write_text(text, encoding="utf-8")
            return controlla.check(path, profile)

    def assert_clean(self, report):
        self.assertEqual((report.errors, report.warnings), ([], []))

    def assert_one(self, messages, part):
        self.assertEqual(len([m for m in messages if part in m]), 1, messages)


class ExamplesTest(CheckTest):
    def test_examples_are_clean_and_detected(self):
        for path, expected in ((CLASSIC, "classico"), (OPEN_WORLD, "open-world")):
            with self.subTest(path.name):
                profile, report = controlla.check(path)
                self.assertEqual(profile, expected)
                self.assert_clean(report)


class DetectionTest(CheckTest):
    def test_scenes_without_clue_rows_are_a_braccio(self):
        self.assertEqual(self.check("## Scene\n\n## Indizi\n")[0], "a-braccio")
        self.assertEqual(self.check("## Scene\n\n## Indizi\n\n| I1 | x | R1 | S1 | |\n")[0], "classico")

    def test_places_win_over_scenes(self):
        self.assertEqual(self.check("## Luoghi\n\n## Scene\n\n## Indizi\n\n| I1 | x | R1 | S1 | |\n")[0], "open-world")

    def test_the_flag_wins_over_detection(self):
        self.assertEqual(self.check(open_world(), "a-braccio")[0], "a-braccio")


class ClassicTest(CheckTest):
    def setUp(self):
        self.text = CLASSIC.read_text(encoding="utf-8")

    def test_two_clues_for_a_revelation_fail(self):
        # R3 has I7, I8, I9 and I10: move two of them to another revelation.
        text = self.text
        for clue in ("I9", "I10"):
            line = next(l for l in text.splitlines() if l.startswith(f"| {clue} "))
            text = text.replace(line, line.replace("| R3 ", "| R1 "))
        _, report = self.check(text)
        self.assert_one(report.errors, "R3 ha 2 indizi (minimo 3)")

    def test_old_header_and_plain_quotes_still_pass(self):
        body = self.text.split("---\n", 2)[2].replace("> [!leggi]\n", "")
        _, report = self.check("# Titolo\n\n**Sistema:** Kulthos · **Formato:** one-shot\n" + body)
        self.assert_clean(report)

    def test_a_handout_is_not_read_aloud_text(self):
        _, report = self.check(self.text.replace("[!leggi]", "[!documento] Lettera"))
        self.assert_one(report.errors, "S1: manca il testo da leggere")

    def test_a_column_mark_hides_nothing(self):
        text = self.text
        for old in ("## Orologio", "## Scene", "**Da non perdere qui**", "**Cosa succede da sé**"):
            self.assertIn(old + "\n", text)
            text = text.replace(old + "\n", old + " {laterale}\n")
        profile, report = self.check(text)
        self.assertEqual(profile, "classico")
        self.assert_clean(report)


class OpenWorldTest(CheckTest):
    def test_the_small_document_is_clean(self):
        self.assert_clean(self.check(open_world())[1])

    def test_no_place_fails(self):
        _, report = self.check(open_world(place="Nessun titolo."))
        self.assert_one(report.errors, "nessun luogo")

    def test_no_npc_section_fails(self):
        _, report = self.check(open_world().replace("## PNG: moventi e scopi", "## Persone"))
        self.assert_one(report.errors, "«PNG»")

    def test_a_column_mark_hides_no_section(self):
        text = open_world()
        for name in ("PNG: moventi e scopi", "Se nessuno interviene", "Luoghi", "Sfide"):
            text = text.replace(f"## {name}\n", f"## {name} {{principale}}\n")
        profile, report = self.check(text)
        self.assertEqual(profile, "open-world")
        self.assert_clean(report)

    def test_missing_parts_warn(self):
        cases = {
            "manca la sezione «## Se nessuno interviene»": ("## Se nessuno interviene", "## Calendario"),
            "manca la sezione «## Rivelazioni»": ("## Rivelazioni e colpi di scena", "## Segreti"),
            "sfida «Ada»: manca «Difficoltà e pericolo": ("**Difficoltà e pericolo delle prove**", "**Prove**"),
            "«sistema» è vuoto": ("sistema: Not the End", "sistema:"),
        }
        for message, (old, new) in cases.items():
            with self.subTest(message):
                _, report = self.check(open_world().replace(old, new))
                self.assertEqual(report.errors, [])
                self.assert_one(report.warnings, message)

    def test_read_aloud_missing_or_out_of_range_warns(self):
        text = open_world()
        for replacement, message in (
            ("Niente.", "luogo «L1. Il molo»: manca il testo da leggere"),
            ("> [!leggi]\n> Troppo corto.", "luogo «L1. Il molo»: il testo da leggere ha 2 parole"),
            ("> [!leggi]\n> " + "pioggia " * 96, "luogo «L1. Il molo»: il testo da leggere ha 96 parole"),
        ):
            with self.subTest(message):
                _, report = self.check(text.replace(READ_ALOUD, replacement, 1))
                self.assert_one(report.warnings, message)

    def test_wrong_not_the_end_numbers_warn(self):
        for test in (
            "Entrare è difficile (3 b).",
            "Entrare è facilissimo (2 b).",
            "Entrare è quasi impossibile (5 b).",
            "Entrare è molto pericoloso (esci di scena estraendo 4 b).",
            "Entrare è per niente pericoloso (esci di scena estraendo 4 b).",
        ):
            with self.subTest(test):
                _, report = self.check(open_world(test))
                self.assertEqual(report.errors, [])
                self.assert_one(report.warnings, "non segue la scala")

    def test_right_not_the_end_numbers_pass(self):
        for test in (
            "Entrare è facilissimo (1 b). Diventa difficilissima (5 b) di notte.",
            "Entrare è quasi impossibile (6 b) e poco pericoloso (esci di scena se estrai 4 b).",
            "Entrare è normale (3 b) ed estremamente pericoloso (1 b).",
            "Entrare è facile (2 b) e per niente pericoloso (nessuno guarda).",
        ):
            with self.subTest(test):
                self.assert_clean(self.check(open_world(test))[1])

    def test_words_of_other_systems_warn_only_in_not_the_end(self):
        extra = "Il master decide quando i PG arrivano. I PNG restano."
        _, report = self.check(open_world(extra=extra))
        self.assert_one(report.warnings, "scrivi «eroi», non «PG»")
        self.assert_one(report.warnings, "scrivi «narratore», non «master»")
        self.assert_clean(self.check(open_world(system="Kulthos", extra=extra))[1])


class CommonTest(CheckTest):
    def test_common_errors_hold_in_every_profile(self):
        bad = "\n## Note\n\nUna riga — vietata.\n**Campo:** attaccato.\n\nvisual: a harbour\n"
        for profile in controlla.PROFILES:
            with self.subTest(profile):
                _, report = self.check(open_world() + bad, profile)
                self.assert_one(report.errors, "trattino «—» vietato")
                self.assert_one(report.errors, "manca una riga vuota")
                self.assert_one(report.errors, "«visual:» fuori dall'appendice")

    def test_a_braccio_warns_for_system_and_npcs(self):
        _, report = self.check("---\ntitolo: Prova\nsistema:\n---\n\n## Contesto\n")
        self.assertEqual(report.errors, [])
        self.assertEqual(len(report.warnings), 2)

    def test_a_braccio_checks_not_the_end_only_for_that_system(self):
        text = open_world("Entrare è difficile (3 b).", extra="I PG arrivano.")
        _, report = self.check(text, "a-braccio")
        self.assertEqual(report.errors, [])
        self.assert_one(report.warnings, "non segue la scala")
        self.assert_one(report.warnings, "scrivi «eroi», non «PG»")

    def test_a_braccio_of_another_system_gets_neither_warning(self):
        text = open_world("Entrare è difficile (3 b).", system="Kulthos", extra="I PG arrivano.")
        self.assert_clean(self.check(text, "a-braccio")[1])


class WritingAidsTest(CheckTest):
    BARE = "sfida «Ada»: manca il testo da leggere"
    SHORT = "«Ada»: «Approfondimenti» ha"

    def without_challenge_text(self, **parts):
        head, tail = open_world(**parts).split("## Sfide")
        return head + "## Sfide" + tail.replace(READ_ALOUD, "")

    def with_insights(self, text):
        return open_world() + "\n" + text + "\n"

    def test_a_bare_challenge_warns_once_in_the_shapes_without_scenes(self):
        for section in ("Sfide", "Sfide {principale}"):
            text = self.without_challenge_text(system="Kulthos").replace("## Sfide", f"## {section}")
            for profile in ("open-world", "a-braccio"):
                with self.subTest(section=section, profile=profile):
                    _, report = self.check(text, profile)
                    self.assertEqual(report.errors, [])
                    self.assertEqual(len(report.warnings), 1, report.warnings)
                    self.assert_one(report.warnings, self.BARE)

    def test_a_sheet_needs_no_read_aloud_text(self):
        text = self.without_challenge_text(system="Kulthos").replace("## Sfide", "## Schede")
        for profile in ("open-world", "a-braccio"):
            with self.subTest(profile):
                self.assert_clean(self.check(text, profile)[1])

    def test_a_handout_or_a_comment_is_not_the_challenge_text(self):
        for block in ("> [!documento] Lettera\n> Cara Ada.", f"<!--\n{READ_ALOUD}\n-->"):
            with self.subTest(block[:10]):
                text = self.without_challenge_text().replace("### Ada\n", f"### Ada\n\n{block}\n")
                self.assert_one(self.check(text, "a-braccio")[1].warnings, self.BARE)

    def test_the_classic_profile_allows_a_bare_challenge(self):
        # The classic example keeps its sheets under «Schede», with no read-aloud text.
        text = CLASSIC.read_text(encoding="utf-8")
        self.assertIn("\n## Schede\n", text)
        self.assert_clean(self.check(text, "classico")[1])
        _, report = self.check(self.without_challenge_text(), "classico")
        self.assertEqual([m for m in report.warnings if self.BARE in m], [])

    def test_short_insights_warn_in_every_profile(self):
        text = self.with_insights("**Approfondimenti**\n\n" + "parola " * 39)
        for profile in controlla.PROFILES:
            with self.subTest(profile):
                self.assert_one(self.check(text, profile)[1].warnings, self.SHORT + " 39 parole (almeno 40)")

    def test_the_forms_of_an_insights_field(self):
        words = "parola " * 20
        full = {
            "two paragraphs": f"**Approfondimenti**\n\n{words}\n\n{words}",
            "on the same line": f"**Approfondimenti:** {words}{words}",
            "a column mark": f"**Approfondimenti** {{principale}}\n\n{words}{words}",
            "a bold name inside": f"**Approfondimenti**\n\n{words}\n\n**Ada** sa che {words}",
        }
        for name, text in full.items():
            with self.subTest(name):
                self.assert_clean(self.check(self.with_insights(text))[1])
        short = {
            "empty": ("**Approfondimenti**", 0),
            "a callout does not count": (f"**Approfondimenti**\n\n{words}\n\n> [!riquadro] Note\n> {words}", 20),
            "the next field does not count": (f"**Approfondimenti**\n\n{words}\n\n**Dove:** {words}", 20),
            "the next heading does not count": (f"**Approfondimenti**\n\n{words}\n\n## Note\n\n{words}", 20),
        }
        for name, (text, count) in short.items():
            with self.subTest(name):
                _, report = self.check(self.with_insights(text))
                self.assertEqual(report.errors, [])
                self.assert_one(report.warnings, f"{self.SHORT} {count} parole")


class CommandTest(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def test_profile_on_the_first_line_and_exit_codes(self):
        clean = self.run_script(OPEN_WORLD)
        self.assertEqual(clean.returncode, 0)
        self.assertTrue(clean.stdout.startswith("profilo: open-world"))
        failing = self.run_script(OPEN_WORLD, "--profilo", "classico")
        self.assertEqual(failing.returncode, 1)
        self.assertTrue(failing.stdout.startswith("profilo: classico"))
        self.assertEqual(self.run_script().returncode, 2)


if __name__ == "__main__":
    unittest.main()
