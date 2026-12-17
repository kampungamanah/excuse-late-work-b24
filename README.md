# Two Bosses, One Bus — a late-to-work excuse in one line

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/kampungamanah/excuse-late-work-b24/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/kampungamanah/excuse-late-work-b24/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

This repository holds a tiny Python program built for the make.fun contest “One Line: The Funniest Excuse for Being Late to Work”. When the grader runs it, the program creates `/output` if that folder is missing and writes exactly one line of UTF-8 text to `/output/entry.txt`. There are no dependencies, no network calls, and no console chatter — the file is the whole performance.

## The line

> My cat hid my left shoe at 6:58, sat on my keys at 7:04, and the 7:12 bus left without me — apparently I have two bosses now.

The joke is built as a three-beat morning collapse. Each beat carries a clock time, so the delay feels measured rather than vague: a missing left shoe at 6:58, keys pinned under a cat at 7:04, then the 7:12 bus departing without its passenger. Only after that chain does the final clause reframe everything — the cat was not an obstacle, she was management. Saying that to an actual manager is the extra sting, because it quietly demotes the listener to boss number two.

## Drafts considered

Six candidates were drafted and compared before this one was chosen:

1. Three alarms at 6:30, 6:35 and 6:40 forming a support group that agreed I needed rest and woke me at 7:18.
2. A neighbour's 7:05 sprinkler baptizing my only clean shirt, forcing two changes and a wet-lawn smell.
3. Leaving at 7:02, hitting every red light for 19 minutes, then crawling behind a driving-school car taking its exam very seriously.
4. A 6:52 bus leaving at 6:49, its replacement dying at 7:08, and a taxi following GPS into a parade behind the tuba.
5. A cat hiding a shoe at 6:58, sitting on keys at 7:04, and releasing both for breakfast at 7:11 because she accepts payment in tuna.
6. The chosen version, where the same cat-and-keys opening ends with the 7:12 bus and the two-bosses twist.

Drafts 1–4 leaned on alarms, sprinklers, traffic or parades. Draft 5 had the right animal but spent its punchline on tuna. Draft 6 kept the concrete times, added a real commute consequence with the missed bus, and saved the sharpest turn for the last five words, so it reads aloud in one breath and lands without explanation.

## Running it

```bash
python3 -P -s main.py
cat /output/entry.txt
```

The output is 125 characters, comfortably inside the contest gate of 1 to 140 UTF-8 characters, and it is a single line with no trailing blank lines. The program uses only the Python standard library, so it runs the same way locally and in the grader's sandbox.

## Licence

Released under the MIT licence; see `LICENSE` for the full text.
