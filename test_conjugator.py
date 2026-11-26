import unicodedata
import unittest

from Verb_Conjugator_for_French import VERBS, TENSES, conjugate_verb, table


class FrenchForms(unittest.TestCase):
    def test_examples(self):
        for verb, tense, subject, expected in [
            ("finir", "présent", "je", "finis"), ("aller", "présent", "ils/elles", "vont"),
            ("vendre", "présent", "il/elle/on", "vend"), ("être", "imparfait", "vous", "étiez"),
            ("manger", "imparfait", "nous", "mangions"), ("manger", "imparfait", "je", "mangeais"),
            ("commencer", "imparfait", "je", "commençais"), ("commencer", "imparfait", "vous", "commenciez"),
            ("acheter", "futur", "tu", "achèteras"), ("venir", "futur", "nous", "viendrons"),
            ("voir", "imparfait", "nous", "voyions"), ("faire", "futur", "je", "ferai"),
        ]:
            with self.subTest(verb=verb, tense=tense):
                self.assertEqual(conjugate_verb(verb, tense)[subject], expected)

    def test_scope(self):
        for verb in VERBS:
            for tense in TENSES:
                self.assertEqual(len(conjugate_verb(verb, tense)), 1 if verb == "falloir" else 6)
        self.assertEqual(conjugate_verb("falloir", "futur"), {"il": "faudra"})
        with self.assertRaises(ValueError):
            conjugate_verb("partir")

    def test_spelling(self):
        self.assertEqual(conjugate_verb(unicodedata.normalize("NFD", " ÊTRE ")), conjugate_verb("être"))
        self.assertIn("j’habite\n", table("habiter", "présent"))
        self.assertIn("je suis\n", table("être", "présent"))
