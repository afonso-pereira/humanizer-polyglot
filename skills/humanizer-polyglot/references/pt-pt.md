# Português de Portugal

Percentages show the share of texts with the form. "PT" is pages on `.pt` sites from before 2021, "BR" is `.br` sites, and "AI" is Portuguese chatbot replies. The method is in the repo's `research/` folder; you don't need it to edit. The word figures come mostly from 2023 to 2025 models. Newer ones avoid many of those words, so weigh the "Newer models" section more.

## 1. Spelling norm: decide first

- **Keep the norm the text uses.** Never "update" *actualização* to *atualização*, or the reverse.
- **One or two stray words** follow the norm of the rest.
- **If the text is evenly mixed, or you are writing something new, ask or follow the user's saved preference.** With neither, use **pre-AO90**, this fork's default, and say so in one line.
- To change the default, edit the line above.

`check_edit.py` (see `SKILL.md`) reports mixed norms and Brazilian forms. Add `--norm pre` or `--norm ao` to test for one norm. Without scripts, check by eye. The usual slip is a lowercase month in a pre-AO90 text (*14 de novembro* beside *actualização*).

Pre-AO90 in brief: *acção, direcção, projecto, objectivo, actual, óptimo, adoptar, excepção, percepção, facto*; *vêem, lêem*; *pára* (verb); *jóia, heróico*; *hão-de, há-de*; *fim-de-semana, auto-estrada, anti-social*; *Janeiro, Primavera*.

**Don't invent consonants.** Models asked for pre-AO90 write *producção, conducção, relacção, situacção*. The right forms in both norms are *produção, condução, redução, tradução, relação, situação, solução, edição, contrato, autor, prática, conjunto*. Both norms also share *facto, contacto, secção, ficção, convicção, pacto, impacto, ideia, voo*.

## 2. Brazilian forms

The clearest sign that a pt-PT text came from a model. In our sample only 3 of 957 Portuguese replies were clearly European. A Brazilian writer's text or quotation is not an error: keep it.

| Trait | Write | PT / BR / AI |
|---|---|---|
| está fazendo | está a fazer | gerund: 1 / 17 / 12 |
| sua empresa, meu pai | **a** sua empresa, **o** meu pai | article: 44 / 22 / 15 |
| se trata, me disse | trata-se, disse-me | enclisis: 54 / 22 / 32 |
| em um, em uma | num, numa | 2 / 18 / 10 to 27 |
| você pode | pode, podes, or the noun: *o cliente pode* | você: 5 / 25 / 29 |

**Restore the missing article before a possessive,** except in address (*meu caro*), after *ser* when it is natural (*é meu*), and in set phrases (*a meu ver, em meu nome*).

**Pronoun placement.** After the verb in a plain affirmative main clause. Before it after a negative, *que* and other subordinators, question words, *já, ainda, também, só, sempre, talvez*, and *todos, tudo, alguém, ninguém*: *não se trata, já lhe disse, quem me ligou*. Mesoclisis (*dir-lhe-ei, far-se-ia*) is correct in formal text. In conversation, prefer *vou dizer-lhe*.

**Address.** Keep *tu*, *o senhor* or *a senhora*, or the bare third person. Written *você* can sound blunt. *Vocês* is the normal plural.

**Vocabulary.** ecrã (tela), telemóvel (celular), utilizador (usuário), ficheiro (arquivo), equipa (equipe), registo (registro, cadastro), planear (planejar), gerir (gerenciar), monitorização (monitoramento), formação (treinamento), aceder a (acessar), apagar (deletar), partilhar (compartilhar), transferir or descarregar (baixar), palavra-passe (senha), desporto, autocarro, comboio, casa de banho, pequeno-almoço, telefonema (ligação), arrendar and renda for a home (alugar, aluguel), morada (endereço, except for a website), tradução certificada (juramentada), fato = suit, facto = fact. Also *económico, género, António, connosco*.

## 3. The patterns in Portuguese

- **§1** não se trata apenas de X, mas de Y; não só X como também Y (AI 4, PT 1); mais do que X, é Y; the split "Não é X. É Y."
- **§2** E isso faz toda a diferença. É simples assim. Fica a reflexão. O futuro começa agora.
- **§3** no fundo, a verdade é que; a chave está em; em última análise.
- **§4** vamos por partes; vamos mergulhar em; é com enorme satisfação que; a boa notícia?; sejamos honestos.
- **§5** não me interpretem mal; isto não significa que; há quem diga que.
- **§12** in clusters: crucial (4 / 0.5), abordagem (5 / 0.8), fundamental (8 / 3), essencial (7 / 3), significativamente, de forma eficaz, robusto, abrangente, explorar and mergulhar (figurative), optimizar, jornada.
- **§15** , garantindo; , promovendo; , permitindo; , reflectindo; , contribuindo para. Gerund clauses are normal Portuguese (39% of PT pages). The tell is one that comments on a plain fact. So is *, o que mostra / reflecte / permite* (8 to 19 / 1).
- **§18** serve como, afigura-se como, constitui, assume-se como. Use *é*, *tem*.
- **§22** Claro!; Aqui está uma sugestão (10 / 0); É importante notar que (4 / 0); Lembre-se de que; Em resumo; Se quiser, posso.
- **Official filler:** *sublinhou a importância de, reafirmou o compromisso com, destacou a necessidade de* (up to 35 / 0.7 in news). Say what was decided or said, or cut it.
- **Missing small words:** *inscrição através de email, aula com início em Outubro*. Put back the articles, prepositions and verbs: *inscreva-se por email*. Check the preposition in relatives: *a primeira coisa em que reparei*.
- **Ideas acting like people:** *a escola acredita, o método convida*. If it is a habit, name who does it.
- **Noun piles:** *a optimização da gestão do tempo permitiu a melhoria da produtividade*. Put the verbs back: *a equipa organizou melhor o tempo e passou a fazer mais*.
- **Office Portuguese** in a friendly text: venho por este meio, no sentido de, proceder a, o mesmo as a pronoun. Fix it only when the register is wrong.

**Newer models:**

These are shapes, not a phrase list. The same move in other words counts, and the same words doing honest work don't.

- **§1** A parte mais difícil não foi X. Foi Y.; Não é razão para desistir. É razão para fazer bem.
- **§4** O que aprendi:; A resposta curta (ou honesta) é; o meu conselho é simples:
- **§28** *por isso*, *o que a torna*, *é uma melhoria clara* right after a fact
- **§29** Se preferir A... Se preferir B...; Alguns... Outros...; Vale a pena. / Faz sentido. as a one-line verdict
- **§30** Nem tudo correu bem.; Isso explica, mas não desculpa.; Obrigado por ter partilhado a sua experiência; Acreditamos que
- **Endings and copy:** *Ideal para* plus three moments; fragments without a verb, in threes

## 4. English in disguise (§27)

fazer sentido is fine; *faz a diferença* is fine. Replace: endereçar um problema (tratar, resolver); assumir que for *supor que*; eventualmente meaning "in the end" (por fim); suportar for *apoiar* or *ser compatível com*; aplicar a uma vaga (candidatar-se a); no final do dia as "in the end"; realizar for *perceber*; em ordem a; tomar vantagem de (aproveitar); ter um impacto em, repeated (afectar, or say how); começar pequeno (começar por pouco); a resposta curta é.

## 5. Punctuation and format

- **Dashes (§8).** The travessão opens dialogue and marks asides. A spaced en dash is on 22% of PT pages and 2% of AI replies, so it is not a tell. Keep the writer's. Don't replace dashes with colons.
- **Quotes (§21).** « » and “ ” are both correct. Keep the writer's.
- **Titles.** Capital on the first word and names only.
- **Numbers.** 3,5; 1500 without a space, but 12 000; 10 €; 25 %, or 25% if the writer does; 15h30; 3 de Março de 2026 (AO90: março).
- **Email.** *Olá, Ana,* or *Cara Ana,*. Close with *Cumprimentos* or *Com os melhores cumprimentos*. "Espero que este email o encontre bem" is a calque: cut it.

## 6. Leave alone

These appear on lists of "AI words" but were as common or more common in human text: *cada vez mais, no âmbito de, bem como, conta com, por outro lado, assim, realizar, panorama, potenciar, no entanto*. Also leave *pois, aliás, ora, portanto, lá, cá, então*, diminutives, regional words, and *haver de*. The passive is normal in legal, technical and administrative text.

## 7. Examples

> **Antes:** Não se trata apenas de uma nova funcionalidade, mas de uma nova forma de trabalhar em equipe. Com ela, seus colaboradores podem editar o mesmo arquivo em tempo real, garantindo maior produtividade.
> **Depois:** Com a nova funcionalidade, os seus colaboradores podem editar o mesmo ficheiro em tempo real.

(If the writer measured the productivity gain, ask for the number and keep the claim.)

> **Antes:** A actualização do sistema foi concluída com sucesso, reflectindo o nosso compromisso contínuo com a segurança.
> **Depois:** Concluímos a actualização do sistema.

> **Manter:** O projecto não está atrasado. Está à espera da licença.

> **Manter:** Isto anda cada vez mais caro, pá. Ontem paguei 4 € por uma tosta.

## 8. Final check

Articles before possessives; pronouns after the verb; no *estar* + gerund; one spelling norm, with no invented consonants; no comment tacked on with a gerund; no moral at the end.
