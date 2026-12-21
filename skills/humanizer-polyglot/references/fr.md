# Français

Percentages show AI replies, then human web pages from before 2021. The method is in the repo's `research/` folder; you don't need it to edit. The word figures come mostly from 2023 to 2025 models. Newer ones avoid many of those words, so weigh the "Newer models" section more.

## 1. Variety and register: decide first

- Keep *tu* or *vous*. Keep inclusive forms (*étudiant·e·s*) or their absence as the writer has them.
- **France, Belgium, Switzerland, Quebec.** Keep *septante, nonante, courriel, fin de semaine, déjeuner* in their local senses.
- **On.** Human pages used *on* four times as often as AI replies (8 / 29). In conversational text, *nous* or a passive can often go back to *on*. Leave *nous* in formal text.
- **Spoken markers.** *Du coup* (0.1 / 1.2), dropped *ne*, *ça*, *bon, ben, quand même* are human. Keep them in informal text. Don't sprinkle them in.

## 2. The patterns in French

- **§1** ce n'est pas X, c'est Y; il ne s'agit pas seulement de X, mais de Y; plus qu'un X, un véritable Y; non seulement... mais aussi (2.3 / 1.2) with an empty first half.
- **§2** Et c'est là toute la différence. Tout est dit. Une chose est sûre :
- **§3** au fond; la vraie question est; en fin de compte (0.5 / 0.1).
- **§4** Plongeons dans; Soyons honnêtes; La bonne nouvelle ?; Spoiler.
- **§5** Il ne s'agit pas de dire que; certains diront que.
- **§7** connector ladders: *De plus* (5 / 1.7), *Cependant* (10 / 3), *Ainsi, En outre*. Drop the ones that link nothing.
- **§12** in clusters: crucial (6 / 0.3), essentiel (13 / 3), rôle clé (3 / 0.1), défis (5 / 0.7), optimiser (4 / 0.3), approche, fondamental, de manière efficace, robuste, explorer (figurative).
- **§15** participle riders: , offrant (3 / 1); , favorisant; , garantissant; , contribuant à; , soulignant; , permettant de (6 / 3). Make a sentence with a subject, or cut.
- **§18** se positionne comme, s'impose comme, constitue, se veut. Use *est, a*.
- **§22** Voici un exemple (17 / 2); Bien sûr !; En résumé (10 / 0.2); En conclusion (4 / 0); Il est important de noter que (4 / 0.1); Il convient de noter (2 / 0.1); Assurez-vous de (3 / 0.3); J'espère que cela vous aide; Si vous le souhaitez, je peux.
- **Noun style.** *la mise en place de l'optimisation des processus* becomes *on a simplifié la procédure*. Administrative French does this too: fix it only where the register is wrong.

**Newer models:**

- **§1** La partie la plus difficile n'a pas été technique. Ce sont les clients.; un complément, pas une obligation; elle ne produit pas de chaleur : elle la déplace.
- **§4** Ce que j'en retiens :; La réponse honnête :; Sur le papier, c'était simple. En pratique; la cause est la même :.
- **§28** ce qui explique; ce qui limite; signe de; Cette baisse confirme; Ces échanges permettront de.
- **§29** Certains rangeaient... D'autres n'avaient...; two courtesies in a row; two or three polished sentences in every section.
- **§30** Nous aimons aussi transmettre; une petite irrégularité qui fait sa personnalité; Pour moi, la performance repose sur; Ensemble, faisons.

## 3. English in disguise (§27)

| Calque | French |
|---|---|
| faire du sens | avoir du sens |
| adresser un problème | traiter, s'attaquer à |
| faire une différence | compter, changer quelque chose |
| définitivement = definitely | vraiment, sans aucun doute |
| éventuellement = eventually | finalement, à terme |
| supporter = support | soutenir, prendre en charge |
| appliquer pour un poste | postuler à |
| en termes de, everywhere | pour, côté, or rephrase |
| à la fin de la journée = in the end | au bout du compte |
| prendre avantage de | profiter de |
| opportunité, everywhere | occasion, possibilité |
| J'espère que ce message vous trouve bien | cut it |
| compatible lave-vaisselle | passe au lave-vaisselle |
| foire aux sciences | fête de la science, expo-sciences |

Trade loanwords (*feedback, brief, sprint*) stay when the reader uses them. Quebec often prefers French terms.

## 4. Punctuation and format

- **Spaces.** France: a no-break space before `:` `;` `!` `?` `%` `€` and inside « ». Quebec: before `:` and inside « », but usually not before `;` `!` `?`. Belgium follows France. Switzerland often uses thin spaces, or none. Keep the text's convention, and make it consistent.
- **Quotes (§21).** « » is standard, and was on 22% of human pages against 3% of AI replies. Straight quotes in polished prose should become « », unless the format needs them. Quotes inside quotes use “ ”.
- **Dashes (§8).** Asides use a spaced en or em dash, or commas or parentheses. AI replies used em dashes less than people did (0.7 / 2.7), so a dash is not a tell.
- **Titles.** Capital on the first word and names only: *Les avantages du télétravail*. Days, months, languages and nationality adjectives are lowercase.
- **Capitals keep accents:** *À, École, État*. Keep œ in *œuvre, cœur*.
- **Numbers.** 3,5; 12 000; 10 € (Quebec: 10 $); 25 %; 15 h 30; 3 mars 2026; 1er mars.
- **Letters.** *Bonjour Madame,* then a capital on the next line. Formal closings are ritual. Keep *Veuillez agréer* where it belongs, and don't add it to a short email.

## 5. Leave alone

On many lists of AI phrases, but as common or more common in human text: *en effet* (1.3 / 5.3), *par ailleurs* (0.5 / 1.9), *de nos jours, de plus en plus, force est de constater, néanmoins, grâce à, au cœur de, incontournable, notamment, un véritable*. They can still be filler. Cut them for that reason only. *N'hésitez pas à* (3 / 2) is ordinary in email.

## 6. Examples

> **Avant :** Il est important de noter que notre nouvelle application n'est pas seulement un outil, c'est un véritable partenaire du quotidien, offrant une expérience fluide et intuitive.
> **Après :** Notre nouvelle application est fluide et facile à prendre en main.

> **Avant :** Bien sûr ! Voici le message : Nous rencontrons actuellement des défis au niveau de la livraison. En résumé, votre colis arrivera jeudi au lieu de mardi.
> **Après :** Nous avons du retard dans les livraisons : votre colis arrivera jeudi au lieu de mardi.

> **À garder :** On n'a pas perdu les sauvegardes. On a perdu les clés.

> **À garder :** Du coup on a pris le train de 8 h, et franchement c'était mieux.

## 7. Final check

Participle riders; connector ladders; « » and spaces; no Title Case; *on* or *nous* as the writer would; no announced importance.
