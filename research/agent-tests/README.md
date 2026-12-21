# Agent tests

Run in December 2026 to test versions 1.0.0 and 1.1.0. Every step was done by a separate agent that saw only its own files.

1. **Writers** (Claude Sonnet, Haiku, and Opus for pt-PT) wrote from plain briefs. They weren't told what the texts were for.
2. **Editors** (Claude Sonnet) loaded the skill in a fresh session. Human web texts from before 2021 were mixed in.
3. **Critics** (Claude Opus) judged shuffled, unlabelled versions. They listed AI patterns and errors, scored each text from 1 (a model) to 5 (a person), and chose the version they would publish.

## Round 1: version 1.0.0

240 AI texts from 16 briefs, and 28 human texts.

| | Original | After 1.0.0 |
|---|---|---|
| AI texts, patterns per text | 4.6 | 4.0 |
| AI texts, human score | 2.41 | 2.75 |
| AI texts, errors per text | 1.11 | 1.05 |
| Human texts, human score | 4.96 | 4.96 |

It returned 134 of the 240 AI texts unchanged. Of the 106 it changed, critics preferred the edit in 101, the original in 2, and neither in 3.

## Round 2: unseen texts

80 AI texts from 10 new briefs, and 21 new human texts. Critics judged a random 28 of the AI texts, with all versions side by side.

| 28 AI texts | Original | 1.0.0 | 1.1.0 | 1.1.0, four texts per agent |
|---|---|---|---|---|
| Patterns per text | 6.0 | 5.5 | 4.3 | 4.7 |
| Errors per text | 1.6 | 1.5 | 1.3 | 1.5 |
| Human score | 2.21 | 2.50 | 3.07 | 2.86 |
| Unchanged | | 18 | 9 | 11 |
| Better / worse than the original | | 10 / 0 | 19 / 0 | 16 / 1 |

Where 1.1.0 and 1.0.0 differed, critics ranked 1.1.0 higher in 18 of 18. The 21 human texts scored 4.76 before and 4.86 after. 19 came back unchanged; the other two were a machine-translated page and one with a typo fixed.

## What the tests changed

- "Leave it" now needs evidence of a person.
- Smooth but generic drafts are rebuilt from their facts.
- New patterns §28 to §30, and a "Newer models" list in each guide.
- After round 2, step 6 was tightened, because edits had sometimes hardened a claim ("muitas vezes" became "quase sempre") or dropped a promise. **That last change has not been retested.**

## Limits

- Writers, editors, and critics are all Claude models. They may share blind spots, and critics may favour shorter texts.
- Critics aren't native readers. No person has judged these texts yet.
- 28 texts is a small sample: four per variety.
- Edited texts still read closer to a model than to a person: 3.07 out of 5, against 4.8 for real human text.

The human texts are third-party web pages, so they aren't included here. AI texts, edits, and verdicts are.
