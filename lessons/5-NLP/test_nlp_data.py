"""Offline tests for 13-TextRep/nlpdata.py (the torchtext replacement).

Expected values were produced by torchtext 0.18.0 (see the optional live
parity test at the bottom, which runs only when torchtext is installed).
"""
import hashlib
import importlib.util
import os
import pathlib
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
NLPDATA = HERE / "13-TextRep" / "nlpdata.py"


def load_module(path):
    spec = importlib.util.spec_from_file_location("nlpdata_under_test", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


nd = load_module(NLPDATA)

TOKEN_CASES = [
    ("He said: \"Hello!\"", ["he", "said", "hello", "!"]),
    ("Wall St. Bears (Reuters) it's; ok?", ["wall", "st", ".", "bears", "(", "reuters", ")", "it", "'", "s", "ok", "?"]),
    ("a<br />b\tc", ["a", "b", "c"]),
    ("", []),
]


class TokenizerTests(unittest.TestCase):
    def test_basic_english(self):
        tok = nd.get_tokenizer("basic_english")
        for text, expected in TOKEN_CASES:
            with self.subTest(text=text):
                self.assertEqual(tok(text), expected)

    def test_unknown_tokenizer_rejected(self):
        with self.assertRaises(Exception):
            nd.get_tokenizer("spacy")

    def test_ngrams(self):
        toks = ["here", "we", "are", "again", "here"]
        self.assertEqual(list(nd.ngrams_iterator(toks, 1)), toks)
        self.assertEqual(
            list(nd.ngrams_iterator(toks, 3)),
            toks + ["here we", "we are", "are again", "again here",
                    "here we are", "we are again", "are again here"],
        )


class VocabTests(unittest.TestCase):
    def test_insertion_order_and_counter_untouched(self):
        from collections import Counter
        c = Counter(["b", "a", "a", "c"])
        v = nd.make_vocab(c, min_freq=1)
        self.assertEqual(v.get_itos(), ["b", "a", "c"])
        self.assertEqual(dict(c), {"b": 1, "a": 2, "c": 1})
        self.assertEqual(len(v), 3)
        self.assertEqual(v["a"], 1)

    def test_min_freq_and_specials(self):
        from collections import Counter
        c = Counter(["b", "a", "a", "c", "c"])
        v = nd.make_vocab(c, min_freq=2, specials=["<pad>", "<unk>"])
        self.assertEqual(v.get_itos(), ["<pad>", "<unk>", "a", "c"])
        last = nd.make_vocab(c, min_freq=2, specials=["<pad>"], special_first=False)
        self.assertEqual(last.get_itos(), ["a", "c", "<pad>"])

    def test_oov_needs_default_index(self):
        from collections import Counter
        v = nd.make_vocab(Counter(["a", "<unk>"]), specials=None)
        with self.assertRaises(RuntimeError) as cm:
            v["zebra"]
        self.assertEqual(str(cm.exception), "Token zebra not found and default index is not set")
        v.set_default_index(v["<unk>"])
        self.assertEqual(v["zebra"], 1)
        self.assertEqual(v.lookup_indices(["a", "zebra"]), [0, 1])
        with self.assertRaises(RuntimeError):
            v.lookup_token(99)


class LoaderTests(unittest.TestCase):
    CSV = '"3","Title one","Body, with comma"\n"1","T2","B2"\n'

    def test_read_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.csv")
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(self.CSV)
            self.assertEqual(
                nd.read_ag_news_csv(p),
                [(3, "Title one Body, with comma"), (1, "T2 B2")],
            )

    def test_download_checks_hash(self):
        with tempfile.TemporaryDirectory() as d:
            src = pathlib.Path(d) / "src.csv"
            src.write_bytes(self.CSV.encode("utf-8"))
            digest = hashlib.sha256(src.read_bytes()).hexdigest()
            dest = pathlib.Path(d) / "out" / "x.csv"
            dest.parent.mkdir()
            nd.download_file(src.as_uri(), str(dest), digest)
            self.assertEqual(dest.read_bytes(), src.read_bytes())
            bad = pathlib.Path(d) / "out" / "bad.csv"
            with self.assertRaises(Exception):
                nd.download_file(src.as_uri(), str(bad), "0" * 64)
            self.assertFalse(bad.exists())

    def test_load_ag_news_from_file_url(self):
        with tempfile.TemporaryDirectory() as d:
            srcdir = pathlib.Path(d) / "src"
            srcdir.mkdir()
            files = {}
            for split in ("train", "test"):
                name = split + ".csv"
                (srcdir / name).write_bytes((self.CSV + (self.CSV if split == "train" else "")).encode("utf-8"))
                files[split] = (name, hashlib.sha256((srcdir / name).read_bytes()).hexdigest())
            root = pathlib.Path(d) / "data"
            train, test = nd.load_ag_news(str(root), base_url=srcdir.as_uri() + "/", files=files)
            self.assertEqual(len(train), 4)
            self.assertEqual(len(test), 2)
            self.assertEqual(test[0][0], 3)
            # second call reuses the cached files
            train2, _ = nd.load_ag_news(str(root), base_url="file:///does/not/exist/", files=files)
            self.assertEqual(train, train2)


class CopyConsistencyTests(unittest.TestCase):
    def test_torchnlp_copies_identical(self):
        copies = sorted(HERE.glob("*/torchnlp.py"))
        self.assertGreaterEqual(len(copies), 1)
        digests = {hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest() for p in copies}
        self.assertEqual(len(digests), 1, [str(p) for p in copies])

    def test_nlpdata_copies_identical(self):
        copies = sorted(HERE.glob("*/nlpdata.py"))
        digests = {hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest() for p in copies}
        self.assertEqual(len(digests), 1, [str(p) for p in copies])


try:
    import torchtext  # noqa: F401
    from torchtext.data.utils import get_tokenizer as tt_get_tokenizer
    from torchtext.data.utils import ngrams_iterator as tt_ngrams
    from torchtext.vocab import vocab as tt_vocab
    HAVE_TORCHTEXT = True
except Exception:
    HAVE_TORCHTEXT = False


@unittest.skipUnless(HAVE_TORCHTEXT, "torchtext not installed (optional parity check)")
class TorchtextParityTests(unittest.TestCase):
    def test_parity(self):
        from collections import Counter
        tt, ours = tt_get_tokenizer("basic_english"), nd.get_tokenizer("basic_english")
        for text, _ in TOKEN_CASES:
            self.assertEqual(tt(text), ours(text))
        toks = ["here", "we", "are", "again", "here"]
        self.assertEqual(list(tt_ngrams(toks, 3)), list(nd.ngrams_iterator(toks, 3)))
        words = ["b", "a", "a", "c", "c", "d"]
        a = tt_vocab(Counter(words), min_freq=2, specials=["<pad>", "<unk>"])
        b = nd.make_vocab(Counter(words), min_freq=2, specials=["<pad>", "<unk>"])
        self.assertEqual(a.get_itos(), b.get_itos())


if __name__ == "__main__":
    unittest.main()
