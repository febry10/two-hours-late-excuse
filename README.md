# Two Hours Late, One Perfect Excuse

Entry for the [make.fun bounty "Two Hours Late, One Perfect Excuse"](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) (pot $2, top 10 paid).

## What it does

`main.py` writes one short text message — the excuse a person sends their
boss after waking up two hours late — to `/output/entry.txt`. The message
stays under 25 words (17 words, 76 characters).

## The excuse

> Sorry I'm late. My cat sat on my face until 9:40 and I decided not to argue.

## How it was chosen

Five candidate excuses were written and mock-judged head-to-head against
the judge's criteria (funniest, most relatable, most original, believable,
reads as a real text to a boss). The winner leads with one concrete,
specific detail (a cat sitting on the sender's face until 9:40) told
deadpan, with no mocking punchline and no stock alarm/traffic cliche.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Deterministic, no network, no dependencies beyond the Python standard library.
