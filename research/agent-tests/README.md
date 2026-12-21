# Agent tests

Run in December 2026 to test versions 1.0.0 to 1.2.1. Every step was done by a separate agent that saw only its own files.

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

## Round 3: against Humanizer 5.0.2

The 40 AI texts and 9 human texts of round 2 in European Portuguese, Brazilian Portuguese and English. The same model edited them with the original Humanizer 5.0.2 and with this fork. Each version of the fork had its own blind critics, so compare within a table, not across them.

| 1.1.0, human score | Unedited | Humanizer 5.0.2 | Fork | Critics preferred (fork / 5.0.2 / same text) |
|---|---|---|---|---|
| pt-PT (20) | 2.85 | 3.20 | 3.45 | 10 / 2 / 8 |
| pt-BR (10) | 2.60 | 2.90 | 3.30 | 5 / 0 / 5 |
| English (10) | 2.60 | 2.70 | 3.20 | 5 / 1 / 4 |
| All 40 | 2.73 | 3.00 | 3.35 | 20 / 3 / 17 |

| 1.2.0, human score | Unedited | Humanizer 5.0.2 | Fork | Critics preferred (fork / 5.0.2 / same text) |
|---|---|---|---|---|
| pt-PT (20) | 2.45 | 2.75 | 3.05 | 8 / 1 / 11 |
| pt-BR (10) | 2.60 | 2.80 | 3.10 | 6 / 0 / 4 |
| English (10) | 2.90 | 3.00 | 3.30 | 5 / 1 / 4 |
| All 40 | 2.60 | 2.83 | 3.12 | 19 / 2 / 19 |

- Humanizer 5.0.2 left 31 of the 40 AI texts unchanged. Version 1.1.0 left 17, and 1.2.0 left 19. Upstream is written for English.
- 1.1.0 still shifted meaning ("uma parte enorme" became "boa parte") and its editor skipped the spelling checker. In 1.2.0 all three editors ran `check_edit.py` and restored words because of it.
- Version 1.2.0 returned all 9 human texts unchanged.
- Both losses of 1.2.0 came from a deleted thank-you. The checker now reports that too, along with stray spelling in texts that are left alone. **That addition was checked against these edits, but not in a new agent run.**
- 1.2.0 was tuned on these same texts, so its result shows that quality held, not that it generalizes.

## Round 4: one run on new texts

Rounds 1 to 3 shaped the skill, so they can't show that it generalizes. An audit found that the "Newer models" lists quoted round-1 texts, mostly phrases seen in one text. Version 1.2.1 replaced them with general descriptions. Shared four-word sequences between the seven guides and the round-1 files fell from 264 to 79.

The version was then frozen and tested once. [The protocol](round-4/PROTOCOL.md) was written before the edits, and nothing in the instructions changed afterwards. The set has 36 AI texts: 24 real chat replies by OpenAI models (WildChat, English and Brazilian Portuguese) and 12 in European Portuguese by Claude Haiku, which chose its own subjects. Nine human texts were mixed in.

| Human score | Unedited | Humanizer 5.0.2 | 1.2.0 | 1.2.1 | Critics preferred (1.2.1 / 5.0.2 / same text) |
|---|---|---|---|---|---|
| English (12) | 1.00 | 1.58 | 2.08 | 2.08 | 10 / 2 / 0 |
| pt-BR (12) | 1.08 | 1.75 | 2.58 | 2.92 | 11 / 0 / 1 |
| pt-PT (12) | 2.50 | 2.50 | 2.58 | 2.50 | 1 / 0 / 11 |
| All 36 | 1.53 | 1.94 | 2.42 | 2.50 | 22 / 2 / 12 |

- **The gain carries over** to new subjects and to another company's models, in English and Brazilian Portuguese.
- **The copied phrases weren't doing the work.** Critics split 13 to 12 between 1.2.1 and 1.2.0.
- **European Portuguese shows nothing.** 1.2.1 returned 11 of the 12 unchanged, 1.2.0 returned 10 and Humanizer 5.0.2 all 12, although critics found 3.8 AI patterns per text. The skill can still take a tidy AI text for a person's.
- **Human texts were edited too often.** 1.2.1 changed 4 of 9 and 1.2.0 changed 1. Critics ranked all four edits above the source, but the score of the three English texts fell from 4.67 to 3.67.
- **Edits still lose detail.** Critics noted small losses in most rebuilt texts, such as "sometimes", "typically" or a minor point.
- There was one editor and one critic per language, so small differences mean little.

## Round 5: European Portuguese, on published datasets

Round 4 had only Claude Haiku texts in European Portuguese, and the skill left them alone. This round used texts from other sources, still with version 1.2.1:

- answers by EuroLLM, AMALIA and Claude Sonnet 4.6 in [Lusopol](https://huggingface.co/datasets/amalia-llm/lusopol) (CC BY 4.0), and writing tasks by Gemma 3 27B in [Persona Instruction Following](https://huggingface.co/datasets/amalia-llm/persona_instruction_following), both from the AMALIA project;
- news by GPT-4o, Mistral Large and Llama 3.3 70B, with the Portuguese newspaper articles they were modelled on, from [Rodrigues' dataset](https://github.com/flaviarodrigues2/article-llms-misinformation) (only the set based on true news);
- Portuguese web pages from before 2021.

Half the texts were for finding a weakness and half were sealed. In the first half, 1.2.1 edited 19 of 20 AI texts and changed one word in one of 8 human texts. **There was nothing to fix, so the skill stayed the same** and the sealed half was run once, with two blind critics per text ([protocol](round-5/PROTOCOL.md)).

| Human score, mean of two critics | Unedited | Humanizer 5.0.2 | 1.2.1 | Judgements for 1.2.1 / 5.0.2 |
|---|---|---|---|---|
| GPT-4o news (8) | 1.00 | 2.38 | 2.88 | 14 / 2 |
| Mistral Large news (8) | 1.00 | 2.25 | 2.81 | 14 / 2 |
| Claude Sonnet 4.6 answers (5) | 1.00 | 1.00 | 2.40 | 10 / 0 |
| Gemma 3 27B writing (6) | 1.00 | 2.25 | 2.17 | 5 / 7 |
| All 27 AI texts | 1.00 | 2.06 | 2.61 | 43 / 11 |
| 12 human texts | 5.00 | 5.00 | 5.00 | |

- The two critics agreed on 26 of the 27 AI texts: 1.2.1 in 21, Humanizer 5.0.2 in 5.
- Errors per AI text fell from 5.2 to 2.8 with 5.0.2 and to 1.6 with 1.2.1. Many were Brazilian forms in texts meant to be European.
- 1.2.1 left 10 of the 12 human texts unchanged and fixed slips in the other two. Critics preferred both fixes.
- With Gemma's writing tasks it did no better than 5.0.2.
- These AI texts are easy to spot. Round 4 still stands for tidy, specific texts: the skill leaves many of those alone.
- Edits still drop minor points. Critics noted something missing in 37 of 54 judgements, against 47 for 5.0.2.

The texts aren't copied here because some sources state no licence. `split.py` rebuilds the draw and `scores.json` has every score.

## What the tests changed

- "Leave it" now needs evidence of a person.
- Smooth but generic drafts are rebuilt from their facts.
- New patterns §28 to §30, and a "Newer models" list in each guide.
- After round 2, step 6 was tightened, because edits had sometimes hardened a claim ("muitas vezes" became "quase sempre") or dropped a promise. Round 3 showed that this wording wasn't enough.

## Limits

- Editors and critics are all Claude models, and so are the writers of rounds 1 to 3. They may share blind spots, and critics may favour shorter texts.
- Critics aren't native readers. No person has judged these texts yet.
- 28 texts is a small sample: four per variety.
- Edited texts still read closer to a model than to a person: 3.07 out of 5, against 4.8 for real human text.

The human texts are third-party web pages, so they aren't included here. AI texts, edits, and verdicts are.
