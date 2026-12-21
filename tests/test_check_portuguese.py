import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/humanizer-polyglot/scripts"))
from check_portuguese import check  # noqa: E402


def words(text, norm=None):
    return {(kind, word) for _, kind, word, _ in check(text, norm)}


class CheckPortuguese(unittest.TestCase):
    def test_consistent_text_is_clean(self):
        self.assertEqual(words("A direcção do projecto é óptima.", "pre"), set())
        self.assertEqual(words("A direção do projeto é ótima.", "ao"), set())
        self.assertEqual(words("A direcção do projecto é óptima."), set())

    def test_wrong_norm(self):
        self.assertEqual(words("O projeto atual", "pre"), {("ao", "projeto"), ("ao", "atual")})
        self.assertEqual(words("O projecto actual", "ao"), {("pre", "projecto"), ("pre", "actual")})

    def test_mixed_norms_without_a_target(self):
        self.assertEqual(len(words("O projecto atual")), 2)

    def test_words_shared_by_both_norms(self):
        text = "Facto, contacto, secção, prática, conjunto, satisfatório, produção, relação, nação, colete, radiação, traço, pacto."
        self.assertEqual(words(text, "pre") | words(text, "ao"), set())

    def test_invented_consonants(self):
        self.assertIn(("invented", "producção"), words("A producção parou.", "pre"))
        self.assertIn(("invented", "contracto"), words("O contracto acabou.", "pre"))

    def test_brazilian_forms(self):
        found = words("A equipe está fazendo o registro do usuário.", "pre")
        self.assertEqual({w for k, w in found if k == "brazil"}, {"equipe", "está fazendo", "registro", "usuário"})

    def test_months_only_in_dates(self):
        self.assertEqual(words("Chega a 3 de março.", "pre"), {("ao", "março")})
        self.assertEqual(words("Chega em março.", "pre"), set())

    def test_suggestions(self):
        got = {w: s for _, _, w, s in check("atualização, faturação, Projeto", "pre")}
        self.assertEqual(got, {"atualização": "actualização", "faturação": "facturação", "Projeto": "Projecto"})


if __name__ == "__main__":
    unittest.main()
