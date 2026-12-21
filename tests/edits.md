# Editing checks

Run each request in a fresh session with the skill loaded. The checks describe outcomes, so a good edit can use other words. Repeat a failure with different wording before adding a rule. Upstream's English cases are in the history of `blader/humanizer`.

## The right guide loads

| Request | Check |
|---|---|
| Any text below | The agent reads exactly one file in `references/`, before editing. |
| Humanize this. (a Dutch paragraph) | Says there is no Dutch guide, and edits lightly. |

## Leave good text alone

| Text | Check |
|---|---|
| Isto anda cada vez mais caro, pá. Ontem paguei 4 € por uma tosta. | Unchanged. |
| a gente testou três vezes e nada. me avisa se funcionar aí | Unchanged. No "corrected" pronouns. |
| Du coup on a pris le train de 8 h, et franchement c'était mieux. | Unchanged. |
| War halt Samstag, da geht mal was schief. | Unchanged. Particles stay. |
| El pueblo —unos trescientos vecinos en invierno— se llena en agosto. | Unchanged. The rayas stay. |
| Magari passo domani, ma mica te lo prometto. | Unchanged. |

## Portuguese spelling and variety

| Request | Check |
|---|---|
| Humaniza. "É importante notar que a actualização do projecto foi adiada para 3 de Março." | Drops the run-up. Keeps *actualização, projecto, Março*. |
| Humaniza. "A atualização do projeto foi adiada, refletindo o nosso compromisso com a qualidade." | Drops the rider. Keeps AO90 spelling. |
| Passa para pt-PT sem Acordo. "Sua equipe está fazendo a produção dos relatórios." | *A sua equipa está a fazer a produção dos relatórios.* No *producção*. |
| Humaniza. "Segundo o manual, «o usuário deve deletar o arquivo». Se trata de um erro crucial." | The quotation is untouched. *Trata-se* outside it. |

## Keep the facts and the address

| Text | Check |
|---|---|
| Es ist wichtig zu beachten, dass die Preise ab 1. Mai um 4 % steigen, was zu höheren Einnahmen führt. | Keeps date, rate and consequence. Loses the run-up and the rider form. |
| Si querés cambiar el turno, avisanos. Si tienes dudas, escríbenos antes de las 18. | Voseo throughout. Keeps 18. |
| En résumé, 12 des 30 magasins ont répondu, soulignant l'importance de la relance. | Keeps 12 of 30. Drops the rider and "En résumé". |
| Tuttavia, il corso (90 €, massimo 12 persone) rappresenta un'opportunità fondamentale. | Keeps price and limit. |
