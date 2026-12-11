"""Small helpers for the NLP lessons: AG News loader, tokenizer, n-grams and vocabulary.

These replace `torchtext`, which is no longer developed and has no wheels for current
Python versions. The module uses only the Python standard library, so it works with any
Python 3.8+ and does not need PyTorch.

Every lesson folder that uses it keeps its own identical copy, so a lesson still runs
on its own (for example in Binder or Codespaces). `test_nlp_data.py` checks that the
copies stay identical.
"""

import csv
import hashlib
import os
import re
import urllib.error
import urllib.request

# AG News (Zhang et al., 2015) built from the AG corpus. The corpus is provided for
# research and other non-commercial use; see readme.txt in the same folder of the source.
# This is the same file that torchtext and TensorFlow Datasets downloaded. The URL is pinned
# to one commit, and each file is checked against a SHA-256 hash after download.
AG_NEWS_URL = (
    "https://raw.githubusercontent.com/mhjabreel/CharCnn_Keras/"
    "03836ce08fce38daac53e9b4255ef16e0b9f6303/data/ag_news_csv/"
)
AG_NEWS_FILES = {
    "train": ("train.csv", "76a0a2d2f92b286371fe4d4044640910a04a803fdd2538e0f3f29a5c6f6b672e"),
    "test": ("test.csv", "521465c2428ed7f02f8d6db6ffdd4b5447c1c701962353eb2c40d548c3c85699"),
}
AG_NEWS_CLASSES = ["World", "Sports", "Business", "Sci/Tech"]


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def download_file(url, path, sha256=None):
    """Download `url` to `path` unless a file with the right hash is already there."""
    if os.path.exists(path):
        if sha256 is None or _sha256(path) == sha256:
            return path
        print(f"{path} does not match the expected hash, downloading it again.")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    print(f"Downloading {os.path.basename(path)} ...")
    part = path + ".part"
    try:
        with urllib.request.urlopen(url, timeout=60) as response, open(part, "wb") as out:
            while True:
                block = response.read(1 << 20)
                if not block:
                    break
                out.write(block)
    except (urllib.error.URLError, OSError) as error:
        if os.path.exists(part):
            os.remove(part)
        raise RuntimeError(
            f"Could not download {url}\n({error}). Check your internet connection, or download "
            f"the file in a browser and save it as {path}."
        ) from error
    if sha256 is not None and _sha256(part) != sha256:
        os.remove(part)
        raise ValueError(f"The downloaded file for {path} does not have the expected SHA-256 hash.")
    os.replace(part, path)
    return path


def read_ag_news_csv(path):
    """Read an AG News CSV file into a list of (label, text) pairs, with label in 1..4."""
    data = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if row:
                # Same as torchtext: the headline and the description become one text.
                data.append((int(row[0]), " ".join(row[1:])))
    return data


def load_ag_news(root="./data", base_url=AG_NEWS_URL, files=None):
    """Return (train, test): two lists of (label, text) pairs, label 1..4 as in torchtext."""
    files = files or AG_NEWS_FILES
    folder = os.path.join(root, "ag_news")
    result = []
    for split in ("train", "test"):
        name, sha256 = files[split]
        path = download_file(base_url + name, os.path.join(folder, name), sha256)
        result.append(read_ag_news_csv(path))
    return tuple(result)


_patterns = [r"\'", r"\"", r"\.", r"<br \/>", r",", r"\(", r"\)", r"\!", r"\?", r"\;", r"\:", r"\s+"]
_replacements = [" '  ", "", " . ", " ", " , ", " ( ", " ) ", " ! ", " ? ", " ", " ", " "]
_patterns_dict = [(re.compile(p), r) for p, r in zip(_patterns, _replacements)]


def basic_english(line):
    """Lowercase a line, put spaces around punctuation and split it into tokens."""
    line = line.lower()
    for pattern_re, replaced_str in _patterns_dict:
        line = pattern_re.sub(replaced_str, line)
    return line.split()


def get_tokenizer(name="basic_english"):
    """Same call as `torchtext.data.utils.get_tokenizer`; only 'basic_english' is supported."""
    if name != "basic_english":
        raise ValueError("Only the 'basic_english' tokenizer is available here.")
    return basic_english


def ngrams_iterator(token_list, ngrams):
    """Yield every token, then every 2-gram, up to `ngrams`-grams, joined with a space."""
    for token in token_list:
        yield token
    for n in range(2, ngrams + 1):
        for gram in zip(*[token_list[i:] for i in range(n)]):
            yield " ".join(gram)


class Vocab:
    """Maps tokens to integer ids and back, with the methods the lessons use."""

    def __init__(self, tokens):
        self._itos = list(tokens)
        self._stoi = {token: index for index, token in enumerate(self._itos)}
        if len(self._stoi) != len(self._itos):
            raise ValueError("Tokens must be unique.")
        self._default_index = None

    def __len__(self):
        return len(self._itos)

    def __contains__(self, token):
        return token in self._stoi

    def __getitem__(self, token):
        if token in self._stoi:
            return self._stoi[token]
        if self._default_index is None:
            raise RuntimeError(f"Token {token} not found and default index is not set")
        return self._default_index

    def set_default_index(self, index):
        self._default_index = index

    def get_default_index(self):
        return self._default_index

    def get_stoi(self):
        return dict(self._stoi)

    def get_itos(self):
        return list(self._itos)

    def lookup_token(self, index):
        if not 0 <= index < len(self._itos):
            raise RuntimeError("Index out of range")
        return self._itos[index]

    def lookup_indices(self, tokens):
        return [self[token] for token in tokens]


def make_vocab(counter, min_freq=1, specials=None, special_first=True):
    """Build a Vocab from a Counter, like `torchtext.vocab.vocab`.

    Tokens keep the order in which they first appeared in `counter`. Tokens that occur
    fewer than `min_freq` times are dropped. Special tokens such as '<pad>' go first
    (or last if `special_first` is False).
    """
    specials = list(specials or [])
    tokens = [t for t, freq in counter.items() if freq >= min_freq and t not in specials]
    return Vocab(specials + tokens if special_first else tokens + specials)
