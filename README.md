# Humanizer Polyglot

An agent skill that rewrites AI-sounding text so it reads like the person who wrote it, in the language they wrote it in. It is a fork of [blader/humanizer](https://github.com/blader/humanizer) 5.0.2.

| Language | Guide |
|---|---|
| English | [en.md](skills/humanizer-polyglot/references/en.md) |
| Portuguese, Portugal (pre-AO90 or AO90) | [pt-pt.md](skills/humanizer-polyglot/references/pt-pt.md) |
| Portuguese, Brazil | [pt-br.md](skills/humanizer-polyglot/references/pt-br.md) |
| Spanish | [es.md](skills/humanizer-polyglot/references/es.md) |
| French | [fr.md](skills/humanizer-polyglot/references/fr.md) |
| German | [de.md](skills/humanizer-polyglot/references/de.md) |
| Italian | [it.md](skills/humanizer-polyglot/references/it.md) |

## Small context

The agent reads one shared file of about 1,900 words, then only the guide for the text's language, 600 to 1,450 words. Upstream loads about 3,500 words for English alone.

## What differs from upstream

- Each guide lists native forms of the patterns, calques from English, punctuation, and **habits to leave alone**. The guides are written for each language, not translated.
- Common "AI words" were checked against human web text from before ChatGPT. Several popular ones failed, such as *cada vez mais*, *en effet*, *cabe destacar* and *heutzutage*, so the guides say to leave them.
- European Portuguese keeps the writer's spelling norm, with pre-AO90 as the default when nothing settles it. A small script reports mixed norms, invented consonants (*producção*) and Brazilian forms.

Method, tables and limits: [research/measurements.md](research/measurements.md).

## Does it work?

Version 1.2.1 was tested blind on texts it had never seen, against Humanizer 5.0.2. Scores run from 1 (a model) to 5 (a person).

| | Unedited | Humanizer 5.0.2 | This fork | Preferred: fork / 5.0.2 |
|---|---|---|---|---|
| English (12) | 1.0 | 1.6 | 2.1 | 10 / 2 |
| Brazilian Portuguese (12) | 1.1 | 1.8 | 2.9 | 11 / 0 |
| European Portuguese (27) | 1.0 | 2.1 | 2.6 | 21 / 5 |

**Other projects do better in European Portuguese.** In a later test, critics preferred [insforca/PortuguesSkill](https://github.com/insforca/PortuguesSkill) (30 to 18) and [arkanums/humanizar](https://github.com/arkanums/humanizar) (29 to 19) to version 1.3.0, with almost the same scores. Version 1.3.0 also did worse than 1.2.1 in small English and Spanish samples, and better in German and French.

It isn't invisible: real human texts score near 5. It can leave a tidy AI text alone, as it did with 11 of 12 by Claude Haiku in European Portuguese, and it edited 4 of 9 human texts in one run and 2 of 12 in another, so tell it when a text is yours. The critics were AI agents, not people. Details and scores: [research/agent-tests](research/agent-tests/README.md).

## Install

Claude Code:

```
/plugin marketplace add afonso-pereira/humanizer-polyglot
/plugin install humanizer-polyglot@humanizer-polyglot
```

Other agents: `npx skills add afonso-pereira/humanizer-polyglot`, or copy `skills/humanizer-polyglot/` to the agent's skills folder.

If you also have the original Humanizer installed, disable one of them. Both answer to the same requests.

## Use

- `/humanizer-polyglot` and then the text.
- "Revê este texto em português de Portugal, sem Acordo Ortográfico."
- Paste two or three paragraphs of your own writing to match your voice.

Check an edit for changed numbers, hedges and lost thanks, in any of the seven varieties:

```
python3 skills/humanizer-polyglot/scripts/check_edit.py --lang pt-pt before.md after.md
```

Check Portuguese spelling directly:

```
python3 skills/humanizer-polyglot/scripts/check_portuguese.py --norm pre text.md
```

## Limits

- It improves writing. It doesn't promise to pass AI detectors, and it doesn't tell you who wrote a text.
- The Spanish, French, German and Italian guides have not been reviewed by native speakers. Corrections are welcome.
- No person has blind-tested it yet, only AI agents.

## Credits

- [Humanizer](https://github.com/blader/humanizer) by Siqi Chen: the method and patterns §1 to §26, which draw on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).
- Ideas in version 1.3.0, reworded and measured here:
  - [arkanums/humanizar](https://github.com/arkanums/humanizar): the second reading, missing small words, ideas acting like people.
  - [insforca/PortuguesSkill](https://github.com/insforca/PortuguesSkill): sentence length as a sign, and measuring it.
  - [marmbiz/humanizer-de](https://github.com/marmbiz/humanizer-de): the check for hidden characters.

## License

MIT. Original work copyright Siqi Chen; see [LICENSE](LICENSE). Sources are credited in [research/README.md](research/README.md).
