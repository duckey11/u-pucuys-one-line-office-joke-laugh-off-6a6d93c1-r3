# One-Line Office Joke Laugh-Off

[![Python](https://img.shields.io/badge/python-3-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Deterministic](https://img.shields.io/badge/output-deterministic-brightgreen)](main.py)

Entry for the make.fun bounty **One-Line Office Joke Laugh-Off**
(`u-pucuys-one-line-office-joke-laugh-off-6a6d93c1`), round 3.

## The joke

> My manager scheduled a meeting to discuss why we have too many meetings, then booked a follow-up to decide what the first meeting decided.

One line, 138 characters. A manager who fights meeting overload with more
meetings: the meeting about meetings, then a follow-up to decide what the
first meeting decided. Fresh office subject, sharp twist, no recycled
printer or Monday material.

## How to run

```sh
python3 main.py
```

Writes the joke to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when set). Python 3 standard library only, no random, time, or network
access, so repeated runs produce byte-identical output.

## License

MIT, see [LICENSE](LICENSE).
