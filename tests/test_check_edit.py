import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/humanizer-polyglot/scripts"))
from check_edit import COURTESY, WORDS, compare  # noqa: E402


class CheckEdit(unittest.TestCase):
    def test_hardened_claim(self):
        got = compare("Muitas vezes é a mudança mais barata.", "Quase sempre é a mudança mais barata.", "pt-pt")
        self.assertEqual(got, [("lost", "muitas vezes", 1), ("added", "quase sempre", 1)])

    def test_numbers(self):
        got = compare("From 9% to 6%.", "From 9% to 5%.", "en")
        self.assertEqual(got, [("lost", "6", 1), ("added", "5", 1)])

    def test_harmless_rewrite(self):
        self.assertEqual(compare("The shop, which often closes at 6, is small.", "The small shop often closes at 6.", "en"), [])

    def test_lost_thanks(self):
        got = compare("Fechamos em Setembro. Agradecemos a compreensão.", "Fechamos em Setembro.", "pt-pt")
        self.assertEqual(got, [("lost", "every thanks", 1)])

    def test_every_guide_has_words(self):
        guides = {p.stem for p in (ROOT / "skills/humanizer-polyglot/references").glob("*.md")}
        self.assertEqual(guides, set(WORDS))
        self.assertEqual(guides, set(COURTESY))


if __name__ == "__main__":
    unittest.main()
