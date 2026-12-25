# rle-decoder

![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)
![make.fun rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mietrea519-cyber/rle-decoder/rank.svg)
![make.fun reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mietrea519-cyber/rle-decoder/reward.svg)

Entry for the make.fun bounty [Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

`main.py` (Python 3.13, standard library only) decodes one run-length
encoded line such as `a3b2c1` into `aaabbc`. It splits the line into its
letters and its counts with two C-speed `bytes.translate` passes, then
maps each pair through a per-letter cache of prebuilt run bytes for the
common small counts, building and caching larger runs on demand. The
whole decode is a chain of C-level `map` calls with no per-pair Python
loop and no imports beyond `os`, so repeated runs write identical bytes
with as little CPU time as possible.
