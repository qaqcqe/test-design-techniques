import unittest
from interactions import audit


class InteractionTests(unittest.TestCase):
    def setUp(self):
        names = ["A", "B", "C"]
        self.m = dict(factors=names, strength=2,
                      rows=[dict(zip(names, map(int, bits)))
                            for bits in ("000", "011", "101", "110")])

    def test_pairwise_blind_spot(self):
        self.assertEqual(audit(self.m), dict(required=12, designed=12, missing=[]))
        r = audit(dict(self.m, groups=[["C", "A", "B"]]))
        self.assertEqual((r["required"], r["designed"]), (20, 16))
        self.assertIn(dict(A=1, B=1, C=1), r["missing"])

    def test_implied_exclusion(self):
        r = audit(dict(self.m, forbid=[dict(A=1, B=0), dict(B=1, C=0)], rows=[]))
        self.assertEqual(r["required"], 9)
        self.assertNotIn(dict(A=1, C=0), r["missing"])

    def test_duplicates(self):
        self.assertEqual(audit(dict(self.m, rows=self.m["rows"] * 2)), audit(self.m))

    def test_invalid_models(self):
        for change in [dict(rows=[dict(A=1)]), dict(strength=4), dict(groups=[["D"]]),
                       dict(forbid=[dict(A=1)]), dict(forbid=[dict(A=0), dict(A=1)]),
                       dict(rows=[dict(A=0, B=1, C=True)]), dict(forbidden=[])]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                audit(dict(self.m, **change))


if __name__ == "__main__":
    unittest.main()
