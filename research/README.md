# Reproducing the research

Not loaded by the skill. Run from the repo root, with `pyarrow` and `spylls` installed.

1. Put WildChat-4.8M parquet shards (10, 20, 45, 55, 62, 70, 80, 84) in `data/wc/`, the first 60 MB of one mC4 shard per language in `data/mc4/<lang>.gz`, the two Natura dictionaries in `data/preao/`, and NLTK's `europarl_raw` in `data/europarl/`. Clone `samuelevi87/humanizador-ptbr` as `samuelevi87_humanizador-ptbr`.
2. `build.py` makes the two corpora. `disc.py` lists over-represented words. `cand.py` scores the candidate forms. `var.py` compares Portuguese varieties. `check_spelling_table.py` tests the checker.

Texts from the corpora are not included, only counts.

## Prior work read

- [blader/humanizer](https://github.com/blader/humanizer): the base of this fork.
- [SametDemirtas/humanizer-lists](https://github.com/SametDemirtas/humanizer-lists): measured lists for Italian, Spanish, Dutch and German. Marked (HL) in the guides.
- [samuelevi87/humanizador-ptbr](https://github.com/samuelevi87/humanizador-ptbr): Brazilian corpus, frequency study and blind test.
- [arkanums/humanizar](https://github.com/arkanums/humanizar): European Portuguese under AO90.
- [ferr079/humanizer-fr](https://github.com/ferr079/humanizer-fr), [jurigis/avoid-ai-writing-multilingual](https://github.com/jurigis/avoid-ai-writing-multilingual), [jaimeberdejo/humanizer-es](https://github.com/jaimeberdejo/humanizer-es).
- [P3B3](https://arxiv.org/abs/2606.16753): bias toward Brazilian Portuguese in language models.

The guides are newly written. No text was copied from these projects except the upstream material.
