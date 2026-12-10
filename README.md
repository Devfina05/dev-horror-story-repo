# The One-Sentence Dev Horror Story

![make.fun competition](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)
![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Devfina05/dev-horror-story-repo/rank.svg)
![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Devfina05/dev-horror-story-repo/reward.svg)

An entry for the [One-Sentence Dev Horror Story bounty](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) on [make.fun](https://make.fun).

## The story

> On Friday night I deployed a one-line fix, deleted the production database by mistake, and then opened our only backup to find it had been backing up nothing for two years.

One sentence. 172 characters. Three nightmares in a trench coat: a Friday-night deploy, a deleted production database, and a backup that had been backing up nothing for two years.

## How it works

`main.py` writes the story to `/output/entry.txt` (UTF-8, no trailing newline):

```bash
python3 main.py
cat /output/entry.txt
```
