# Measurements

What this fork measured, how, and what it can't show.

## Method

- **AI text:** first assistant replies of 80 words or more, without code, from eight shards of [WildChat-4.8M](https://huggingface.co/datasets/allenai/WildChat-4.8M) (ODC-BY). At most three replies per user, so one person's template can't dominate. Models: GPT-3.5, GPT-4, GPT-4o, GPT-4.1 mini and a few o1-mini.
- **Newer AI text, Brazilian only:** the 180 texts from six model families in [humanizador-ptbr](https://github.com/samuelevi87/humanizador-ptbr).
- **Human text:** one shard per language of [mC4](https://huggingface.co/datasets/allenai/c4), web pages collected before 2021, so before ChatGPT. Portuguese is split by `.pt` and `.br` domains.
- **Score:** the share of texts, cut to 400 words, that contain a form at least once. The ratio adds 0.3 points to each side, so rare forms don't look dramatic.

## Limits

1. **Genre differs.** Chat replies answer questions, and web pages mostly don't. Forms such as "here is a" partly reflect that.
2. **The models are not the newest.** Dash habits in particular change by model. The newer Brazilian set shows more em dashes than people use; the older sets don't.
3. **Italian (220) and German (355) samples are small.** Below about 2%, a figure rests on a handful of texts.
4. **pt-PT has almost no AI sample.** Only 3 of 957 Portuguese replies used clearly European forms, by a word-list test. The pt-PT AI column is Portuguese of any variety.
5. **Spaced en dashes on web pages** often sit in page titles, so the human figure is inflated.
6. **Regular expressions count forms, not intent.** They can't measure §2, §3, §5 or §26. Those come from upstream and from reading.
7. **No native-speaker review yet** of the es, fr, de and it guides, and no blind preference test.

## European and Brazilian Portuguese

Share of texts with the form.

| Form | `.pt` | `.br` | AI |
|---|---|---|---|
| estar a + inf | 11.4 | 0.1 | 0.2 |
| estar + gerund | 1.3 | 17.4 | 12.2 |
| sentence-initial proclisis | 3.0 | 1.8 | 2.2 |
| enclisis -se/-lhe/-nos | 54.3 | 21.9 | 32.4 |
| mesoclisis | 1.2 | 0.2 | 0.0 |
| você(s) | 5.4 | 24.9 | 29.4 |
| por favor | 0.7 | 1.1 | 2.3 |
| gerund clause ", Xndo" | 38.7 | 40.3 | 55.7 |
| a gente | 0.9 | 2.4 | 1.8 |
| article+possessive "a sua" | 44.2 | 21.7 | 15.2 |
| no início adv: "Pra" | 0.7 | 5.5 | 5.6 |
| pre-AO cç/ct | 15.0 | 0.5 | 0.3 |
| AO | 29.5 | 43.8 | 39.4 |
| «» | 5.9 | 1.3 | 0.3 |
| em dash | 2.8 | 3.5 | 3.4 |
| en dash | 21.6 | 25.6 | 1.9 |
| R/€ before | 3.2 | 0.2 | 0.0 |
| € after | 7.3 | 0.0 | 0.3 |

## Spelling checker

`check_portuguese.py` was compared with the pre-AO90 and AO90 dictionaries of [Projecto Natura](https://natura.di.uminho.pt/) (October 2025), which are not redistributed here.

| Text | Old-spelling words found | Share of occurrences |
|---|---|---|
| Europarl, Portuguese, about 2000 | 6,225 occurrences, 215 words | 99.7% |
| `.pt` web pages | 3,660 occurrences, 240 words | 98.6% |

In the other direction it finds 97.9% of new-spelling occurrences on `.pt` pages, leaving out month names, which it checks only inside full dates. All 298 suggested old spellings exist in the pre-AO90 dictionary. It reported an invented consonant on 0.4% of `.pt` pages, mostly code identifiers such as `producto_id`. Some Brazilian hits are real European words in another sense (*fato*, a suit; *tela*, a canvas), so treat them as questions.

## Portuguese (AI: any variety; human: `.pt` sites)

957 AI texts, 2,952 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `_bold` | 29.3 | 0.5 | 38.2 |
| `aqui (?:está¦estão¦vai¦vão) (?:um¦uma¦algum)` | 9.7 | 0.0 | 30.0 |
| `claro!` | 5.1 | 0.1 | 13.5 |
| `é importante (?:notar¦lembrar¦destacar¦salientar¦referir¦ressaltar)` | 4.0 | 0.0 | 12.8 |
| `_emoji` | 7.0 | 0.5 | 9.4 |
| `(?:se quiser¦se desejar¦caso queira)[^.]{0,20}posso` | 2.2 | 0.0 | 7.5 |
| `lembre-se` | 4.1 | 0.3 | 7.2 |
| `em resumo` | 2.6 | 0.1 | 6.7 |
| `crucia(?:l¦is)\b` | 3.7 | 0.5 | 5.1 |
| `abordagem` | 4.9 | 0.8 | 4.8 |
| `de forma (?:eficaz¦eficiente¦clara¦significativa)` | 2.1 | 0.3 | 4.2 |
| `refletindo¦reflectindo` | 1.4 | 0.1 | 3.8 |
| `(?:papel¦importância¦função) (?:crucial¦fundamental¦central)` | 1.5 | 0.2 | 3.8 |
| `para garantir` | 3.7 | 1.0 | 3.1 |
| `mergulh` | 2.1 | 0.5 | 3.0 |
| `otimiz¦optimiz` | 3.9 | 1.2 | 2.9 |
| `fundamenta(?:l¦is)\b` | 7.7 | 2.6 | 2.8 |
| `significativamente` | 1.6 | 0.4 | 2.8 |
| `garantindo` | 2.5 | 0.7 | 2.8 |
| `além disso` | 9.4 | 3.2 | 2.8 |
| `essencia(?:l¦is)\b` | 7.3 | 2.6 | 2.6 |
| `não (?:só¦apenas)\b[^.]{3,80}\b(?:mas¦como) também` | 4.0 | 1.4 | 2.6 |
| `promovendo` | 2.2 | 0.7 | 2.6 |
| `contribuindo para` | 1.0 | 0.2 | 2.5 |
| `em suma` | 0.8 | 0.2 | 2.4 |
| `permitindo` | 4.0 | 1.5 | 2.3 |
| `destacando` | 1.3 | 0.4 | 2.3 |
| `desbloque` | 0.9 | 0.2 | 2.3 |
| `explorar` | 4.2 | 1.7 | 2.3 |
| `não hesite` | 0.5 | 0.1 | 2.0 |
| `abrangente` | 1.0 | 0.4 | 1.9 |
| `(?:vale¦cabe) (?:a pena )?(?:ressaltar¦destacar¦lembrar¦salientar)` | 0.3 | 0.0 | 1.8 |
| `possui` | 5.1 | 2.7 | 1.8 |
| `jornada` | 4.3 | 2.4 | 1.7 |
| `robust[oa]s?\b` | 0.9 | 0.4 | 1.7 |
| `no entanto` | 7.9 | 4.8 | 1.6 |
| `cenário` | 2.7 | 1.6 | 1.6 |
| `a chave (?:está¦para)` | 0.3 | 0.1 | 1.5 |
| `impulsion` | 0.8 | 0.5 | 1.3 |
| `potencializ` | 0.2 | 0.1 | 1.3 |
| `em última análise` | 0.1 | 0.0 | 1.2 |
| `neste contexto¦nesse contexto` | 0.5 | 0.4 | 1.2 |
| `ecossistema` | 0.4 | 0.3 | 1.1 |
| `_emdash` | 3.1 | 2.8 | 1.1 |
| `por outro lado` | 1.0 | 0.9 | 1.1 |
| `não (?:é¦se trata) (?:só¦apenas¦somente)` | 0.5 | 0.5 | 1.1 |
| `faz toda a diferença` | 0.0 | 0.0 | 1.0 |
| `assim,` | 4.9 | 5.0 | 1.0 |
| `espero que (?:isto ¦isso )?(?:ajude¦esteja)` | 0.0 | 0.0 | 0.9 |
| `em conclusão` | 0.0 | 0.0 | 0.9 |
| `realizar` | 3.3 | 3.8 | 0.9 |
| `no fundo` | 0.4 | 0.6 | 0.8 |
| `importa (?:referir¦salientar¦sublinhar)` | 0.0 | 0.1 | 0.7 |
| `no mundo (?:de hoje¦atual¦actual)` | 0.0 | 0.1 | 0.7 |
| `no coração d` | 0.2 | 0.5 | 0.7 |
| `cada vez mais` | 1.1 | 2.0 | 0.6 |
| `mais do que (?:um¦uma)\b` | 0.1 | 0.4 | 0.6 |
| `de salientar` | 0.0 | 0.2 | 0.6 |
| `panorama` | 0.1 | 0.4 | 0.5 |
| `experiência única` | 0.0 | 0.3 | 0.5 |
| `alavanc` | 0.0 | 0.3 | 0.5 |
| `foi realizad` | 0.0 | 0.3 | 0.5 |
| `bem como` | 1.8 | 4.3 | 0.5 |
| `potenci(?:ar¦a¦ando)\b` | 0.0 | 0.5 | 0.4 |
| `conta com` | 0.0 | 2.1 | 0.1 |
| `_guillemets` | 0.3 | 5.8 | 0.1 |
| `no âmbito d` | 0.1 | 4.0 | 0.1 |
| `_endash spaced` | 1.6 | 21.5 | 0.1 |

## Portuguese, Brazil (AI: 180 texts from newer models; human: `.br` sites)

180 AI texts, 6,000 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `_bold` | 81.1 | 0.7 | 81.4 |
| `aqui (?:está¦estão¦vai¦vão) (?:um¦uma¦algum)` | 13.3 | 0.1 | 32.7 |
| `_emoji` | 17.2 | 0.7 | 18.4 |
| `espero que (?:isto ¦isso )?(?:ajude¦esteja)` | 5.0 | 0.0 | 15.9 |
| `crucia(?:l¦is)\b` | 7.2 | 0.2 | 14.6 |
| `(?:se quiser¦se desejar¦caso queira)[^.]{0,20}posso` | 3.9 | 0.0 | 14.0 |
| `em resumo` | 5.0 | 0.1 | 13.8 |
| `ecossistema` | 4.4 | 0.2 | 10.2 |
| `não hesite` | 2.8 | 0.0 | 9.2 |
| `claro!` | 3.3 | 0.1 | 9.1 |
| `(?:papel¦importância¦função) (?:crucial¦fundamental¦central)` | 3.9 | 0.2 | 9.0 |
| `significativamente` | 3.9 | 0.2 | 7.6 |
| `permitindo` | 7.2 | 0.8 | 7.2 |
| `mais do que (?:um¦uma)\b` | 2.8 | 0.1 | 7.1 |
| `jornada` | 10.0 | 1.2 | 6.6 |
| `impulsion` | 5.6 | 0.7 | 6.0 |
| `explorar` | 4.4 | 0.6 | 5.6 |
| `não (?:só¦apenas)\b[^.]{3,80}\b(?:mas¦como) também` | 6.1 | 0.9 | 5.5 |
| `para garantir` | 8.9 | 1.6 | 5.0 |
| `otimiz¦optimiz` | 7.2 | 1.2 | 4.9 |
| `robust[oa]s?\b` | 3.3 | 0.5 | 4.8 |
| `mergulh` | 3.3 | 0.5 | 4.6 |
| `não (?:é¦se trata) (?:só¦apenas¦somente)` | 3.3 | 0.5 | 4.4 |
| `no coração d` | 2.2 | 0.3 | 4.2 |
| `de forma (?:eficaz¦eficiente¦clara¦significativa)` | 2.2 | 0.3 | 4.1 |
| `essencia(?:l¦is)\b` | 10.6 | 2.5 | 3.8 |
| `faz toda a diferença` | 1.1 | 0.1 | 3.7 |
| `refletindo¦reflectindo` | 1.1 | 0.1 | 3.3 |
| `garantindo` | 2.8 | 0.8 | 2.7 |
| `fundamenta(?:l¦is)\b` | 10.6 | 3.8 | 2.6 |
| `abordagem` | 2.8 | 0.9 | 2.6 |
| `foi realizad` | 3.9 | 1.4 | 2.5 |
| `contribuindo para` | 1.1 | 0.3 | 2.5 |
| `_emdash` | 8.3 | 3.5 | 2.3 |
| `lembre-se` | 1.1 | 0.4 | 2.0 |
| `destacando` | 1.1 | 0.4 | 2.0 |
| `além disso` | 8.3 | 4.5 | 1.8 |
| `cenário` | 3.9 | 2.8 | 1.4 |
| `no entanto` | 5.6 | 4.2 | 1.3 |
| `potencializ` | 0.6 | 0.4 | 1.2 |
| `importa (?:referir¦salientar¦sublinhar)` | 0.0 | 0.0 | 1.0 |
| `em conclusão` | 0.0 | 0.0 | 1.0 |
| `de salientar` | 0.0 | 0.0 | 1.0 |
| `potenci(?:ar¦a¦ando)\b` | 0.0 | 0.0 | 0.9 |
| `no mundo (?:de hoje¦atual¦actual)` | 0.0 | 0.0 | 0.9 |
| `em última análise` | 0.0 | 0.0 | 0.9 |
| `possui` | 6.1 | 7.1 | 0.9 |
| `realizar` | 4.4 | 5.4 | 0.8 |
| `por outro lado` | 0.6 | 0.8 | 0.8 |
| `experiência única` | 0.0 | 0.1 | 0.7 |
| `em suma` | 0.0 | 0.1 | 0.7 |
| `a chave (?:está¦para)` | 0.0 | 0.1 | 0.7 |
| `desbloque` | 0.0 | 0.2 | 0.6 |
| `bem como` | 1.7 | 3.0 | 0.6 |
| `no fundo` | 0.0 | 0.2 | 0.6 |
| `_endash spaced` | 14.4 | 25.5 | 0.6 |
| `abrangente` | 0.0 | 0.3 | 0.5 |
| `conta com` | 1.7 | 3.6 | 0.5 |
| `é importante (?:notar¦lembrar¦destacar¦salientar¦referir¦ressaltar)` | 0.0 | 0.3 | 0.5 |
| `neste contexto¦nesse contexto` | 0.0 | 0.4 | 0.4 |
| `alavanc` | 0.0 | 0.4 | 0.4 |
| `promovendo` | 0.0 | 0.5 | 0.4 |
| `panorama` | 0.0 | 0.6 | 0.3 |
| `cada vez mais` | 0.6 | 2.8 | 0.3 |
| `no âmbito d` | 0.0 | 0.8 | 0.3 |
| `(?:vale¦cabe) (?:a pena )?(?:ressaltar¦destacar¦lembrar¦salientar)` | 0.0 | 1.0 | 0.2 |
| `_guillemets` | 0.0 | 1.3 | 0.2 |
| `assim,` | 0.6 | 4.3 | 0.2 |

## Spanish

1,780 AI texts, 6,000 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `_bold` | 41.0 | 0.5 | 52.7 |
| `en resumen` | 8.6 | 0.2 | 19.1 |
| `aquí tienes` | 8.3 | 0.2 | 17.7 |
| `es importante (?:destacar¦señalar¦recordar¦tener en cuenta¦mencionar)` | 4.8 | 0.1 | 12.7 |
| `asegúrate` | 5.4 | 0.2 | 11.5 |
| `¡claro` | 2.9 | 0.1 | 9.0 |
| `crucial` | 5.4 | 0.3 | 8.8 |
| `_emoji` | 12.5 | 1.3 | 7.8 |
| `explorar` | 9.7 | 1.0 | 7.8 |
| `si (?:quieres¦deseas¦necesitas)[^.]{0,30}(?:puedo¦dímelo¦házmelo)` | 2.0 | 0.0 | 7.2 |
| `de manera (?:efectiva¦eficiente¦eficaz¦significativa)` | 2.8 | 0.1 | 7.0 |
| `enfoque` | 7.8 | 1.0 | 6.1 |
| `recuerda que` | 5.4 | 0.7 | 6.1 |
| `en conclusión` | 1.2 | 0.0 | 5.1 |
| `(?:papel¦rol) (?:crucial¦fundamental¦clave)` | 1.9 | 0.1 | 4.9 |
| `no dudes en` | 1.8 | 0.1 | 4.8 |
| `significativamente` | 1.9 | 0.2 | 4.6 |
| `permitiendo` | 2.0 | 0.3 | 3.8 |
| `fomentar` | 2.8 | 0.6 | 3.3 |
| `asegurando` | 1.6 | 0.3 | 3.3 |
| `optimizar` | 1.6 | 0.3 | 3.2 |
| `contribuyendo` | 1.0 | 0.1 | 3.0 |
| `fundamental` | 9.3 | 3.0 | 3.0 |
| `(?:un sinfín¦una variedad) de` | 1.6 | 0.3 | 3.0 |
| `destacando` | 1.3 | 0.3 | 2.8 |
| `una amplia gama` | 1.0 | 0.2 | 2.5 |
| `sin embargo` | 14.4 | 5.8 | 2.4 |
| `esencial` | 4.7 | 1.8 | 2.4 |
| `reflejando` | 0.4 | 0.0 | 2.2 |
| `ecosistema` | 1.0 | 0.3 | 2.0 |
| `no (?:solo¦sólo)\b[^.]{3,80}\bsino` | 5.7 | 2.7 | 2.0 |
| `robust[oa]` | 0.6 | 0.1 | 1.9 |
| `ofrece` | 18.9 | 9.8 | 1.9 |
| `además,` | 11.5 | 6.2 | 1.8 |
| `no (?:es¦se trata de) (?:solo¦sólo¦solamente)` | 0.9 | 0.5 | 1.6 |
| `marca(?:r)? la diferencia` | 0.2 | 0.0 | 1.6 |
| `espero que (?:esto )?(?:te )?ayude` | 0.2 | 0.0 | 1.6 |
| `sumérg` | 0.2 | 0.1 | 1.5 |
| `potenciar` | 0.6 | 0.3 | 1.5 |
| `garantizando` | 0.3 | 0.1 | 1.5 |
| `experiencia única` | 0.3 | 0.1 | 1.4 |
| `lo que permite` | 0.4 | 0.2 | 1.4 |
| `en el mundo (?:actual¦de hoy)` | 0.2 | 0.1 | 1.3 |
| `en el corazón de` | 0.6 | 0.4 | 1.3 |
| `a través de` | 12.3 | 9.9 | 1.2 |
| `en última instancia` | 0.1 | 0.1 | 0.9 |
| `desbloque` | 0.2 | 0.2 | 0.9 |
| `_emdash` | 1.9 | 2.5 | 0.8 |
| `cada vez más` | 0.7 | 1.2 | 0.7 |
| `en definitiva` | 0.2 | 0.5 | 0.6 |
| `panorama` | 0.3 | 0.7 | 0.6 |
| `sin lugar a dudas` | 0.0 | 0.2 | 0.6 |
| `cabe (?:destacar¦señalar¦mencionar)` | 0.2 | 0.8 | 0.5 |
| `fue \w+ad[oa] por` | 0.6 | 1.8 | 0.4 |
| `cuenta con` | 1.5 | 4.4 | 0.4 |
| `_guillemets` | 0.2 | 5.8 | 0.1 |
| `_endash spaced` | 0.6 | 10.7 | 0.1 |

## French

3,485 AI texts, 6,000 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `en résumé` | 9.6 | 0.2 | 20.4 |
| `en conclusion` | 4.4 | 0.0 | 14.2 |
| `il est (?:important¦essentiel¦crucial) de (?:noter¦souligner¦rappeler¦mentionner)` | 3.8 | 0.1 | 11.8 |
| `_bold` | 15.9 | 1.1 | 11.6 |
| `crucia(?:l¦le¦ux¦les)\b` | 5.7 | 0.3 | 9.2 |
| `(?:rôle¦place) (?:crucial¦clé¦essentiel¦central¦primordial)e?` | 3.2 | 0.1 | 8.3 |
| `voici (?:un¦une¦quelques)` | 17.3 | 1.9 | 8.1 |
| `optimiser` | 3.7 | 0.3 | 6.4 |
| `de manière (?:efficace¦efficiente¦significative)` | 1.9 | 0.1 | 6.0 |
| `il convient de (?:noter¦souligner)` | 1.8 | 0.1 | 5.6 |
| `assurez-vous` | 3.3 | 0.3 | 5.5 |
| `défis` | 4.9 | 0.7 | 5.3 |
| `essentiel(?:le¦s¦les)?\b` | 13.1 | 2.6 | 4.6 |
| `en somme` | 1.3 | 0.2 | 3.3 |
| `cependant` | 9.9 | 2.9 | 3.2 |
| `si vous (?:avez¦souhaitez¦voulez)[^.]{0,60}n.hésitez pas` | 0.9 | 0.1 | 2.9 |
| `contribuant` | 0.8 | 0.1 | 2.8 |
| `favorisant` | 1.1 | 0.2 | 2.8 |
| `bien sûr ?[!,]` | 2.9 | 0.8 | 2.8 |
| `de plus,` | 4.9 | 1.7 | 2.6 |
| `offrant` | 3.2 | 1.0 | 2.6 |
| `fondamenta` | 3.2 | 1.1 | 2.5 |
| `si (?:tu veux¦vous (?:voulez¦souhaitez))[^.]{0,8}je peux` | 0.4 | 0.0 | 2.4 |
| `garantissant` | 1.0 | 0.3 | 2.4 |
| `en fin de compte` | 0.5 | 0.1 | 2.2 |
| `explorer` | 2.6 | 1.1 | 2.1 |
| `approche` | 6.3 | 2.9 | 2.1 |
| `soulignant` | 0.6 | 0.1 | 1.9 |
| `permettant` | 5.7 | 2.8 | 1.9 |
| `reflétant` | 0.3 | 0.0 | 1.9 |
| `non seulement\b[^.]{3,90}\bmais` | 2.3 | 1.2 | 1.7 |
| `n.hésitez pas` | 3.2 | 1.8 | 1.7 |
| `robuste` | 1.0 | 0.5 | 1.6 |
| `une (?:large¦vaste) gamme` | 0.6 | 0.3 | 1.6 |
| `écosystème` | 0.4 | 0.2 | 1.3 |
| `notamment` | 7.9 | 6.0 | 1.3 |
| `(?:ce n.est pas¦n.est pas) (?:seulement¦juste¦qu.un)` | 0.3 | 0.2 | 1.3 |
| `_emoji` | 1.0 | 0.8 | 1.1 |
| `dans un monde` | 0.3 | 0.2 | 1.1 |
| `en outre` | 1.4 | 1.3 | 1.1 |
| `j.espère que (?:cela¦ça)` | 0.1 | 0.1 | 1.0 |
| `à l.ère` | 0.1 | 0.1 | 1.0 |
| `il ne s.agit pas (?:seulement¦simplement)` | 0.0 | 0.0 | 0.9 |
| `constitue` | 2.2 | 2.5 | 0.9 |
| `fait la différence` | 0.0 | 0.1 | 0.9 |
| `de nos jours` | 0.2 | 0.3 | 0.9 |
| `grâce à` | 4.2 | 5.1 | 0.8 |
| `force est de constater` | 0.0 | 0.1 | 0.8 |
| `expérience unique` | 0.1 | 0.1 | 0.8 |
| `un(?:e)? véritable` | 0.9 | 1.4 | 0.7 |
| `plong(?:er¦ez¦eons¦ée)` | 0.6 | 1.0 | 0.7 |
| `au cœur d` | 0.8 | 1.5 | 0.6 |
| `néanmoins` | 0.5 | 1.0 | 0.6 |
| `paysage` | 0.7 | 1.6 | 0.6 |
| `de plus en plus` | 0.9 | 2.3 | 0.5 |
| `incontournable` | 0.3 | 1.2 | 0.4 |
| `par ailleurs` | 0.5 | 1.9 | 0.4 |
| `_emdash` | 0.7 | 2.7 | 0.3 |
| `en effet` | 1.3 | 5.3 | 0.3 |
| `du coup` | 0.1 | 1.2 | 0.3 |
| `\bon\b` | 7.6 | 29.3 | 0.3 |
| `_guillemets` | 2.8 | 22.4 | 0.1 |
| `_endash spaced` | 0.4 | 13.2 | 0.1 |

## German

355 AI texts, 6,000 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `_bold` | 41.4 | 1.2 | 28.1 |
| `es ist (?:jedoch )?wichtig` | 12.4 | 0.2 | 26.3 |
| `hier (?:ist¦sind) (?:ein¦eine¦einige)` | 13.0 | 0.3 | 22.1 |
| `um sicherzustellen` | 5.6 | 0.1 | 13.7 |
| `zusammenfassend` | 3.9 | 0.0 | 12.7 |
| `wichtig zu (?:beachten¦betonen¦erwähnen)` | 3.7 | 0.0 | 11.9 |
| `(?:entscheidende¦zentrale¦wichtige¦wesentliche) Rolle` | 4.5 | 0.4 | 7.0 |
| `stellen Sie sicher` | 2.8 | 0.2 | 6.2 |
| `basierend auf` | 4.8 | 0.7 | 5.2 |
| `ich hoffe,? (?:das¦dass¦diese)` | 2.5 | 0.3 | 4.9 |
| `natürlich!¦gerne!` | 1.7 | 0.1 | 4.8 |
| `Ökosystem` | 1.4 | 0.1 | 4.5 |
| `entscheidend` | 6.5 | 1.4 | 4.0 |
| `ermöglicht` | 11.5 | 2.7 | 3.9 |
| `was (?:zu¦bedeutet)` | 9.3 | 2.2 | 3.8 |
| `gewährleist` | 5.6 | 1.4 | 3.4 |
| `bewusst` | 8.7 | 2.6 | 3.1 |
| `sowohl\b[^.]{3,60}\bals auch` | 11.0 | 3.4 | 3.0 |
| `letztendlich` | 2.0 | 0.5 | 2.9 |
| `wenn (?:du möchtest¦Sie möchten)[^.]{0,8}kann ich` | 0.6 | 0.0 | 2.9 |
| `Herausforderungen` | 3.9 | 1.2 | 2.8 |
| `(?:breite Palette¦Bandbreite)` | 2.0 | 0.6 | 2.6 |
| `ganzheitlich` | 1.1 | 0.3 | 2.4 |
| `nachhaltig` | 5.6 | 2.1 | 2.4 |
| `insgesamt` | 10.4 | 4.1 | 2.4 |
| `eine Vielzahl` | 2.5 | 0.9 | 2.4 |
| `maßgeblich` | 1.4 | 0.5 | 2.3 |
| `einzigartig` | 5.9 | 2.5 | 2.2 |
| `gezielt` | 3.4 | 1.4 | 2.2 |
| `(?:es geht¦geht es) nicht (?:nur )?(?:um¦darum)` | 0.6 | 0.1 | 2.2 |
| `optimier` | 3.9 | 1.8 | 2.1 |
| `darüber hinaus` | 4.5 | 2.1 | 2.0 |
| `nicht nur\b[^.]{3,90}\bsondern` | 8.7 | 4.5 | 1.9 |
| `vielfältig` | 3.7 | 1.9 | 1.8 |
| `und (?:trägt¦fördert¦unterstreicht)` | 0.8 | 0.3 | 1.8 |
| `\b(?:dient¦fungiert) als` | 0.6 | 0.2 | 1.7 |
| `zudem` | 8.2 | 4.8 | 1.6 |
| `\bkann\b` | 49.6 | 31.9 | 1.5 |
| `robust` | 1.7 | 1.1 | 1.5 |
| `tauch(?:en¦e) (?:wir¦sie¦ein)` | 0.3 | 0.1 | 1.3 |
| `Herzstück` | 0.3 | 0.2 | 1.2 |
| `wesentlich` | 2.3 | 2.1 | 1.1 |
| `Landschaft` | 2.8 | 2.6 | 1.1 |
| `heutzutage` | 0.6 | 0.6 | 1.0 |
| `_emoji` | 1.4 | 1.6 | 0.9 |
| `immer (?:mehr¦wichtiger)` | 1.4 | 1.6 | 0.9 |
| `außerdem` | 3.9 | 4.7 | 0.8 |
| `im Herzen` | 0.3 | 0.4 | 0.8 |
| `zögern Sie nicht` | 0.0 | 0.1 | 0.7 |
| `in der heutigen` | 0.0 | 0.1 | 0.7 |
| `Mehrwert` | 0.3 | 0.7 | 0.6 |
| `_endash spaced` | 8.7 | 28.1 | 0.3 |
| `\b(?:halt¦eben¦mal¦ja¦doch)\b` | 9.6 | 31.2 | 0.3 |
| `_emdash` | 0.0 | 2.6 | 0.1 |
| `_guillemets` | 0.0 | 4.9 | 0.1 |

## Italian

220 AI texts, 6,000 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `_bold` | 34.1 | 0.6 | 39.7 |
| `ecco (?:un¦una¦alcun¦alcuni¦alcune)` | 24.1 | 0.7 | 25.7 |
| `è importante (?:notare¦sottolineare¦ricordare¦considerare)` | 4.5 | 0.0 | 16.2 |
| `assicurati` | 9.1 | 0.7 | 9.9 |
| `in sintesi` | 3.6 | 0.2 | 8.4 |
| `certo[!.]` | 3.6 | 0.3 | 6.7 |
| `se (?:vuoi¦desideri)[^.]{0,8}posso` | 1.8 | 0.0 | 6.7 |
| `consentendo` | 3.6 | 0.3 | 6.1 |
| `ottimizzare` | 3.6 | 0.4 | 5.6 |
| `in conclusione` | 1.8 | 0.1 | 5.3 |
| `crucial[ei]` | 3.6 | 0.5 | 5.1 |
| `una varietà di` | 1.8 | 0.1 | 4.7 |
| `esplorare` | 4.1 | 0.6 | 4.7 |
| `tuttavia` | 14.1 | 2.9 | 4.6 |
| `significativ` | 7.7 | 1.5 | 4.5 |
| `d.altra parte` | 1.8 | 0.2 | 3.9 |
| `contribuendo` | 1.4 | 0.1 | 3.8 |
| `fondamental[ei]` | 13.6 | 3.5 | 3.7 |
| `approccio` | 5.5 | 1.3 | 3.6 |
| `potenziare` | 1.4 | 0.2 | 3.4 |
| `non (?:è¦si tratta di) (?:solo¦soltanto¦semplicemente)` | 1.8 | 0.3 | 3.4 |
| `garantendo` | 2.7 | 0.6 | 3.4 |
| `riflettendo` | 0.9 | 0.1 | 3.2 |
| `_emoji` | 3.2 | 0.8 | 3.1 |
| `essenzial[ei]` | 5.0 | 1.5 | 2.9 |
| `robust[oa]` | 1.4 | 0.3 | 2.9 |
| `ecosistema` | 0.9 | 0.1 | 2.8 |
| `in modo (?:efficace¦efficiente¦significativo)` | 0.9 | 0.1 | 2.7 |
| `offrendo` | 2.7 | 0.9 | 2.6 |
| `immerg` | 1.4 | 0.4 | 2.4 |
| `rappresenta` | 18.2 | 8.2 | 2.2 |
| `attraverso` | 15.9 | 8.0 | 2.0 |
| `non solo\b[^.]{3,90}\bma` | 4.5 | 2.9 | 1.5 |
| `(?:ruolo¦importanza) (?:cruciale¦fondamentale¦chiave¦centrale)` | 0.5 | 0.3 | 1.3 |
| `valorizzare` | 0.9 | 0.6 | 1.3 |
| `sottolineando` | 0.5 | 0.3 | 1.3 |
| `inoltre` | 8.6 | 7.8 | 1.1 |
| `nel cuore d` | 0.9 | 0.9 | 1.0 |
| `sempre più` | 3.2 | 3.2 | 1.0 |
| `permettendo` | 0.5 | 0.5 | 1.0 |
| `fa la differenza` | 0.0 | 0.0 | 0.9 |
| `panorama` | 0.9 | 1.1 | 0.9 |
| `nel mondo (?:di oggi¦odierno¦attuale)` | 0.0 | 0.1 | 0.9 |
| `non esitare` | 0.0 | 0.1 | 0.8 |
| `esperienza unica` | 0.0 | 0.1 | 0.8 |
| `in definitiva` | 0.0 | 0.1 | 0.7 |
| `spero (?:che )?(?:questo )?(?:ti )?(?:sia¦aiuti)` | 0.0 | 0.1 | 0.7 |
| `un.ampia gamma` | 0.0 | 0.2 | 0.6 |
| `vale la pena` | 0.0 | 0.4 | 0.4 |
| `_emdash` | 0.5 | 1.6 | 0.4 |
| `in quanto` | 0.5 | 2.7 | 0.3 |
| `_endash spaced` | 1.8 | 22.5 | 0.1 |
| `_guillemets` | 0.0 | 7.2 | 0.0 |

## English

2,211 AI texts, 6,000 human texts. Percent of texts.

| Form (regular expression) | AI | Human | Ratio |
|---|---|---|---|
| `vibrant` | 26.1 | 0.3 | 41.8 |
| `reflecting` | 13.7 | 0.2 | 26.3 |
| `highlighting` | 10.6 | 0.2 | 21.8 |
| `_bold` | 30.5 | 1.3 | 19.7 |
| `showcas` | 18.9 | 0.8 | 17.7 |
| `landscape` | 15.2 | 1.4 | 9.4 |
| `crucial` | 7.2 | 0.8 | 7.1 |
| `leverag` | 4.3 | 0.5 | 6.1 |
| `ensuring` | 6.0 | 0.7 | 6.1 |
| `nestled` | 2.8 | 0.3 | 5.4 |
| `seamless` | 4.6 | 0.6 | 5.3 |
| `delve` | 1.8 | 0.1 | 4.9 |
| `pivotal` | 1.4 | 0.1 | 4.5 |
| `foster` | 3.6 | 0.6 | 4.2 |
| `overall,` | 3.2 | 0.5 | 4.2 |
| `i hope this` | 1.2 | 0.1 | 4.0 |
| `tapestry` | 1.2 | 0.1 | 3.8 |
| `additionally` | 4.2 | 0.9 | 3.7 |
| `serves as` | 1.9 | 0.3 | 3.5 |
| `a testament` | 0.9 | 0.1 | 3.3 |
| `_emoji` | 3.2 | 0.9 | 3.0 |
| `testament to` | 0.9 | 0.1 | 2.9 |
| `it.s important to (?:note¦remember)` | 0.7 | 0.1 | 2.8 |
| `in conclusion` | 0.8 | 0.1 | 2.8 |
| `underscor` | 0.7 | 0.1 | 2.6 |
| `feel free` | 1.8 | 0.6 | 2.4 |
| `robust` | 1.9 | 0.7 | 2.2 |
| `not (?:just¦only)\b[^.]{3,80}\b(?:but¦it.s)` | 5.7 | 2.9 | 1.9 |
| `in today.s` | 0.5 | 0.2 | 1.6 |
| `here(?:'s¦ is¦ are) (?:a¦an¦some)` | 12.9 | 8.7 | 1.5 |
| `boasts` | 0.5 | 0.5 | 1.0 |
| `_emdash` | 7.2 | 8.0 | 0.9 |
| `_guillemets` | 0.0 | 2.3 | 0.1 |
| `_endash spaced` | 1.6 | 18.1 | 0.1 |

In the expressions, `¦` stands for the alternation bar.
