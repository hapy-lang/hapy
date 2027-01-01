"""Tests for Hausa mode (#! lang=hausa)."""
import unittest
from hapy.transpiler import transpile
from hapy.exector import run
from hapy.translations import (keywords, operator_words, builtin_functions,
                               kws_source, ops_source, builtin_funcs)


def hausa(code):
    return run(transpile("#! lang=hausa\n" + code), return_output=True)


class TestTranslationTables(unittest.TestCase):
    def test_hausa_and_english_cover_same_concepts(self):
        for table in (keywords, operator_words, builtin_functions):
            self.assertEqual(set(table["hausa"]), set(table["eng"]))

    def test_every_source_word_round_trips(self):
        for source, table in ((kws_source, keywords),
                              (ops_source, operator_words),
                              (builtin_funcs, builtin_functions)):
            for hausa_word, english in source.items():
                self.assertEqual(table["hausa"][english], hausa_word)
                self.assertEqual(table["eng"][english], english)


class TestHausaKeywords(unittest.TestCase):
    def test_if_elif_else(self):
        for x, want in ((5, "1\n"), (2, "2\n"), (0, "3\n")):
            code = f"x = {x};\nin (x > 3) {{ nuna(1); }} kokuma (x > 1) {{ nuna(2); }} imbahakaba {{ nuna(3); }};"
            self.assertEqual(hausa(code), ("", want))

    def test_while(self):
        self.assertEqual(hausa("i = 0;\nindai (i < 2) { nuna(i); i = i + 1; };"), ("", "0\n1\n"))

    def test_for_in(self):
        self.assertEqual(hausa("ma (n cikin [1,2]) { nuna(n); };"), ("", "1\n2\n"))

    def test_def_and_return(self):
        self.assertEqual(hausa("ayyana ja(a) { dawo a; };\nnuna(ja(4));"), ("", "4\n"))

    def test_python_import(self):
        self.assertEqual(hausa("karo py_math;\nnuna(math.floor(2.5));"), ("", "2\n"))

    def test_true_and_false(self):
        self.assertEqual(hausa("nuna(Gaskiya);\nnuna(Karya);"), ("", "True\nFalse\n"))

    def test_class_with_inheritance(self):
        code = """tsarin Mutum {
  yanada suna;
  ayyana __farada__() {};
  ayyana __donnunawa__() { dawo ni.suna; };
  ayyana gaisa() { dawo ni.suna; };
};
tsarin Yaro gada Mutum {
  yanada suna;
  anfani Mutum(suna);
  ayyana __farada__() {};
};
y = Yaro("Audu");
nuna(y.gaisa());
nuna(y);"""
        self.assertEqual(hausa(code), ("", "Audu\nAudu\n"))


class TestHausaOperators(unittest.TestCase):
    def test_arithmetic_words(self):
        code = "nuna(7 hada 3);\nnuna(7 chire 2);\nnuna(8 raba 2);"
        self.assertEqual(hausa(code), ("", "10\n5\n4.0\n"))

    def test_logic_words(self):
        code = "nuna(1 da 0);\nnuna(0 ko 2);"
        self.assertEqual(hausa(code), ("", "0\n2\n"))

    def test_unary_not(self):
        self.assertEqual(hausa("nuna(ba Karya);"), ("", "True\n"))
        self.assertEqual(hausa("x = 1;\nin (ba x) { nuna(1); } imbahakaba { nuna(2); };"), ("", "2\n"))

    def test_binary_ba_is_still_not_equal(self):
        self.assertEqual(hausa("nuna(1 ba 2);"), ("", "True\n"))

    def test_membership(self):
        self.assertEqual(hausa("nuna(2 cikin [1,2]);"), ("", "True\n"))

    def test_shine_assigns(self):
        self.assertEqual(hausa("x shine 5;\nnuna(x);"), ("", "5\n"))


class TestHausaBuiltins(unittest.TestCase):
    def test_builtins(self):
        code = """nuna(kirga([1,2,3]));
nuna(iri(1));
nuna(duka([1,1]));
nuna(lissafta('1+2'));
ma (i cikin tsakanin(2)) { nuna(i); };"""
        self.assertEqual(hausa(code), ("", "3\n<class 'int'>\nTrue\n3\n0\n1\n"))


class TestKnownGaps(unittest.TestCase):
    """Language features that don't parse yet. Each is expected to fail;
    when one is implemented, unittest reports 'unexpected success' so the
    marker can be removed."""

    @unittest.expectedFailure
    def test_none_literal(self):
        self.assertEqual(hausa("x = Babu;\nnuna(x);"), ("", "None\n"))

    @unittest.expectedFailure
    def test_pass_statement(self):
        self.assertEqual(hausa("in (Gaskiya) { wuce; };\nnuna(1);"), ("", "1\n"))

    @unittest.expectedFailure
    def test_from_import(self):
        self.assertEqual(hausa("daga py_math karo sqrt;\nnuna(sqrt(4));"), ("", "2.0\n"))

    @unittest.expectedFailure
    def test_not_in(self):
        self.assertEqual(hausa("nuna(5 ba cikin [1,2]);"), ("", "True\n"))


if __name__ == "__main__":
    unittest.main()
