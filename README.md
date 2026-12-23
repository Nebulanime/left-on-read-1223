# Filed Under Handled

[![make.fun bounty](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/Nebulanime/left-on-read-1223/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/Nebulanime/left-on-read-1223/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

A one-sentence excuse for leaving someone on read, written for the
make.fun bounty "Left on Read, One Sentence: Your Funniest Excuse".

## The entry

> Sorry, I opened it while holding a rotisserie chicken with both hands and then my brain filed you under 'handled' because I felt a strong emotion about it.

## Why it works

The sentence escalates through three excuses, each covering a
different failure:

1. **Body** — "holding a rotisserie chicken with both hands" is a
   concrete, picturable physical reason for not typing. The
   specificity is the joke, and "both hands" closes the one-thumb
   loophole.
2. **Brain** — "my brain filed you under 'handled'" turns forgetting
   into a fake bureaucratic process, as if an internal clerk archived
   the message. The neglect sounds systematic rather than personal.
3. **Heart** — "I felt a strong emotion about it" confesses the
   relatable truth that reacting emotionally to a message can feel
   like answering it. It slightly flatters the recipient: the message
   triggered a feeling, just not a reply.

The apologetic "Sorry" up front keeps the tone charming rather than
defensive, and the whole thing lands as honest confession instead of
a shrug.

## Files

- `main.py` — deterministic, standard-library-only Python script that
  validates the entry and writes it out.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — make.fun owner wallet declaration.

## Usage

```bash
python3 main.py
```

This creates `/output/` if needed and writes the entry to
`/output/entry.txt` with no trailing newline. Before writing, the
script validates that the entry is non-empty, at most 240 characters,
exactly one line, and exactly one sentence (plus single-spacing and
no control characters).

## Expected output

`/output/entry.txt` contains exactly the sentence quoted above:
155 characters, one line, no trailing newline.
