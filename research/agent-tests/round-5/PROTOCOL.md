# Protocol

Written before the test texts were edited.

- Development half (28 texts) was used to look for a weakness. None was found, so the skill was **not** changed: this tests 1.2.1 as released.
- Test half, 39 European Portuguese texts, drawn with a fixed seed: 27 AI (GPT-4o news 8, Mistral Large news 8, Gemma 3 27B writing tasks 6, Claude Sonnet 4.6 answers 5) and 12 human (Portuguese newspapers 6, web pages from before 2021 6). No news story appears in both halves. Gemma appears in both, with different texts.
- Arms: unedited, Humanizer 5.0.2, 1.2.1. Editors: Claude Sonnet, 13 texts per session.
- Two blind critics (Claude Opus) per text, with separate shuffles.
- Measures: human score, pairwise rank, errors, human texts changed.
- One run. Nothing is tuned afterwards.
