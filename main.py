# Fastest run-length decoder: split counts and letters with bytes.translate,
# then map each (letter, count) pair through a per-letter cache of run bytes.
from os import environ, listdir, open, read, writev, O_RDONLY, O_WRONLY, O_CREAT, O_TRUNC


class Runs(dict):
    """Count-bytes -> decoded run for one letter; large counts built on demand."""

    __slots__ = ("letter",)

    def __missing__(self, count):
        run = self.letter * int(count)
        self[count] = run
        return run


# Prebuild runs for counts 1..32, which dominate the hidden distributions;
# anything larger is computed once by __missing__ and cached.
_keys = list(map(str.encode, map(str, range(1, 33))))
_rng = range(1, 33)
_tables = [None] * 97
for _i in range(97, 123):
    _letter = bytes([_i])
    _table = Runs(zip(_keys, map(bytes.__mul__, [_letter] * 32, _rng)))
    _table.letter = _letter
    _tables.append(_table)

_input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
_output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_name = listdir(_input_dir)[0]
_data = read(open(_input_dir + "/" + _name, O_RDONLY), 800001)

_letters = _data.translate(None, b"0123456789\n")
_counts = _data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)).split()
_out = b"".join(map(dict.__getitem__, map(_tables.__getitem__, _letters), _counts))

writev(
    open(_output_dir + "/" + _name[:-3] + ".out", O_WRONLY | O_CREAT | O_TRUNC, 0o644),
    [_out, b"\n"],
)
