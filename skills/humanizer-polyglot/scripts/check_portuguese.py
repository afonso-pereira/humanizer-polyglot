#!/usr/bin/env python3
"""Report spelling-norm and variety problems in European Portuguese text.

    python3 check_portuguese.py --norm pre  text.md   # text must be pre-AO90
    python3 check_portuguese.py --norm ao   text.md   # text must be AO90
    python3 check_portuguese.py             text.md   # flag only a mix of both

Reads stdin when no file is given. It reports and never edits: direct quotations
and proper names may rightly keep another spelling. Exit code 1 means findings.
No dependencies. The list holds common words, so a clean result is not proof.
"""
import argparse
import re
import sys

# Pre-AO90 stem, AO90 stem. Each is matched at the start of a word, after an
# optional prefix. "$" ends the word. ">" marks an AO90 form whose old spelling
# is also accepted under AO90, so only the new one is evidence. "-" means the
# AO90 form drops the hyphens.
PAIRS = """
acção$ ação$|acções$ ações$|accion acion|acciona aciona|activ ativ|actor$ ator$|actores$ atores$|actriz atriz
actua atua|actuá atuá|actuou$ atuou$|actuem$ atuem$|acta$ ata$|actas$ atas$|acto$ ato$|actos$ atos$
direcç direç|direct diret|selecç seleç|seleccion selecion|select selet|protecç proteç|protect protet
correcç correç|colecç coleç|coleccion colecion|infecç infeç|infect infet
projecç projeç|project projet|injecç injeç|inject injet|reacç reaç|reaccion reacion|fracç fraç|fraccion fracion
redacç redaç|redactor redator|objecç objeç|object objet|detecç deteç|detect detet|inspecç inspeç|inspeccion inspecion
inspect inspet|extracç extraç|subtracç subtraç|abstracç abstraç|abstract abstrat|contracç contraç|distracç distraç
atracç atraç|atractiv atrativ|transacç transaç|transaccion transacion|afecç afeç|afect afet|interacç interaç|interact interat
infracç infraç|infractor infrator|refracç refraç|leccion lecion|lectiv letiv|perfeccion perfecion|direccion direcion
adopt adot|excepç exceç|except excet|percepç perceç|perceptív percetív|recepç receç|receptor recetor|receptiv recetiv
concepç conceç|decepç deceç|decepcion dececion|contracept contracet|contracepç contraceç|intercepç interceç
arquitect arquitet|electr eletr|eléctr elétr|electivo eletivo|efectiv efetiv|efectu efetu
trajecto$ trajeto$|trajectos$ trajetos$|trajectór trajetór|tecto$ teto$|tectos$ tetos$|espectácul espetácul|espectacul espetacul
factor$ fator$|factores$ fatores$|factur fatur|fractur fratur|exact exat|reactor reator|tractor trator|director diretor
vector$ vetor$|vectores$ vetores$|vectori vetori|nocturn noturn|insect inset|dialect dialet|predilect predilet|egipto$ egito$
óptimo ótimo|óptima ótima|óptic ótic|optimi otimi|optimiz otimiz|optimis otimis|baptis batis|baptiz batiz|peremptóri perentóri
susceptí suscetí|susceptib suscetib|perspectiv perspetiv|prospect prospet|retrospectiv retrospetiv|conjectur conjetur
objectiv objetiv|subject subjet|adject adjet|respectiv respetiv|
actual atual|jacto$ jato$|jactos$ jatos$|humect humet|táctic tátic|didáctic didátic
didact didat|sintáctic sintátic|invectiv invetiv
vêem$ veem$|lêem$ leem$|crêem$ creem$|dêem$ deem$|prevêem$ preveem$|jóia joia|bóia boia|heróic heroic|paranóic paranoic
estóic estoic|asteróid asteroid|esferóid esferoid|jibóia jiboia|hão-de$ hão$|hei-de$ hei$|hás-de$ hás$|há-de$ há$
fim-de-semana$ -|fins-de-semana$ -|dia-a-dia$ -|auto-estrada autoestrada|auto-avaliaç autoavaliaç|auto-aprend autoaprend
co-financ cofinanc|co-fundador cofundador|anti-social antissocial|anti-sísmic antissísmic|contra-ind contraind|extra-escolar extraescolar
infra-estrutur infraestrutur|mini-saia minissaia|ultra-som ultrassom|semi-autom semiautom|auto-suficien autossuficien
adopção$ adoção$|adopções$ adoções$|colectiv coletiv|colector coletor|colectân coletân|correcto$ correto$|correctos$ corretos$
correcta$ correta$|correctas$ corretas$|correctament corretament|correctiv corretiv|aspecto$ aspeto$|aspectos$ aspetos$|reflect reflet
excepcion excecion|cepticis ceticis|céptic cétic|acepç aceç|ruptur rutur|confecç confeç|confeccion confecion|tracção$ tração$|tracções$ trações$|extracto$ extrato$
extractos$ extratos$|recta$ reta$|rectas$ retas$|rectific retific|introspecç introspeç|prospecç prospeç|expectativ >expetativ|espectro$ >espetro$
conectivid conetivid|dialéctic dialétic|contrafacç contrafaç|proteccionis protecionis|actue$ atue$|anti-rugas$ antirrugas$|espectador espetador
sector$ >setor$|sectores$ >setores$|carácter$ >caráter$|característic >caraterístic|táctil$ >tátil$|co-autor coautor
"""
PREFIX = r"(?:re|inter|des|in|ina|sub|co|bi|pré-?|pre|pós-?|pos|hiper|foto|micro|macro|bio|radio|ultra|multi|ex-|vice-|sub-|contra-?|auto-?|trans|hidro|termo|rectro|retro|psico|geo|im|ar|pro|ante|satis)?"
# Pre-1911 or invented spellings that models produce when asked for "pre-AO90".
HYPER = r"\w*(?:produc[cç]ç|conduc[cç]ç|reduc[cç]ç|introduc[cç]ç|traduc[cç]ç|construc[cç]ç|instruc[cç]ç|relac[cç]ç|situac[cç]ç|soluc[cç]ç|edic[cç]ç|tradic[cç]ç|funcç|contract[oau]|auctor|producto|conducto)\w*|\w*(?:producção|producções|conducção|reducção|introducção|traducção|construcção|instrucção|relacção|situacção|solucção|edicção|condicção|posicção|informacção|opcção|funcção)\w*"
BRAZIL = {
    r"est(?:ou|á|ão|amos|ava|avam|ive) \w+(?:a|e|i)ndo": "estar a + infinitivo",
    r"usuári[oa]s?": "utilizador", r"tela(?:s)?": "ecrã", r"celular(?:es)?": "telemóvel",
    r"equipes?": "equipa", r"planej\w+": "planear, planeamento", r"gerenci\w+": "gerir, gestão",
    r"monitoramento": "monitorização", r"treinamentos?": "formação, treino", r"registros?": "registo",
    r"cadastr\w+": "registo, inscrição", r"acess(?:ar|e|ando)": "aceder", r"deletar": "apagar",
    r"esportes?": "desporto", r"esportiv[oa]s?": "desportivo", r"ônibus": "autocarro", r"mídias?": "media, meios de comunicação",
    r"econômic[oa]s?": "económico", r"acadêmic[oa]s?": "académico", r"eletrônic[oa]s?": "electrónico / eletrónico",
    r"gêneros?": "género", r"prêmios?": "prémio", r"fenômenos?": "fenómeno", r"patrimônio": "património", r"conosco": "connosco",
    r"fatos?": "facto (or 'fato' = suit)", r"contatos?": "contacto", r"locação": "aluguer, arrendamento", r"parabenizar": "dar os parabéns",
}


def compile_pairs():
    pre, ao = [], []
    for item in PAIRS.replace("\n", "|").split("|"):
        if not item.strip():
            continue
        old, new = item.split()
        if old == new:
            continue
        both = new.startswith(">")
        new = new.lstrip(">")
        if not both:
            pre.append((old, new))
        if new != "-" and not old.endswith("-de$"):
            ao.append((new, old))
    return pre, ao


def matcher(stems):
    ends = sorted((s[:-1] for s, _ in stems if s.endswith("$")), key=len, reverse=True)
    opens = sorted((s for s, _ in stems if not s.endswith("$")), key=len, reverse=True)
    body = "|".join([re.escape(s) + r"(?![\w-]*\w)" for s in ends] + [re.escape(s) + r"[\w-]*" for s in opens])
    return re.compile(rf"(?<![\w-]){PREFIX}(?:{body})", re.I)


PRE_STEMS, AO_STEMS = compile_pairs()
PRE_RX, AO_RX = matcher(PRE_STEMS), matcher(AO_STEMS)
HYPER_RX = re.compile(rf"(?<![\w-])(?:{HYPER})(?!\w)", re.I)
MONTHS = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
MONTH_RX = re.compile(r"\b\d{1,2}\.?º? de (" + "|".join(MONTHS + [m.capitalize() for m in MONTHS]) + r")\b")
BRAZIL_RX = [(re.compile(rf"(?<![\w-])(?:{k})(?![\w-])", re.I), v) for k, v in BRAZIL.items()]


def respell(word, stems):
    low = word.lower()
    best = None
    for old, new in stems:
        bare = old.rstrip("$")
        at = low.rfind(bare) if old.endswith("$") else low.find(bare)
        if at < 0 or (old.endswith("$") and not low.endswith(bare)):
            continue
        rank = (at, -len(bare))
        if best is None or rank < best[0]:
            tail = low[at + len(bare):]
            fixed = bare.replace("-", " ") if new == "-" else new.rstrip("$")
            best = (rank, low[:at] + fixed + tail)
    if best is None:
        return None
    return best[1].capitalize() if word[:1].isupper() else best[1]


def check(text, norm=None):
    """Return (line, kind, found, suggestion) tuples."""
    found = []
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        for m in PRE_RX.finditer(line):
            found.append((number, "pre", m.group(), respell(m.group(), PRE_STEMS)))
        for m in AO_RX.finditer(line):
            found.append((number, "ao", m.group(), respell(m.group(), AO_STEMS)))
        for m in MONTH_RX.finditer(line):
            kind = "pre" if m.group(1)[0].isupper() else "ao"
            other = m.group(1).lower() if kind == "pre" else m.group(1).capitalize()
            found.append((number, kind, m.group(1), other))
        for m in HYPER_RX.finditer(line):
            found.append((number, "invented", m.group(), None))
        for rx, hint in BRAZIL_RX:
            for m in rx.finditer(line):
                found.append((number, "brazil", m.group(), hint))
    invented = {(n, w) for n, k, w, _ in found if k == "invented"}
    found = [f for f in found if f[1] not in ("pre", "ao") or (f[0], f[2]) not in invented]
    kinds = {f[1] for f in found}
    if norm:
        wrong = {"pre": "ao", "ao": "pre"}[norm]
        return [f for f in found if f[1] in (wrong, "invented", "brazil")]
    mixed = {"pre", "ao"} <= kinds
    return [f for f in found if f[1] in ("invented", "brazil") or mixed]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("file", nargs="?")
    parser.add_argument("--norm", choices=("pre", "ao"))
    args = parser.parse_args()
    text = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
    label = {"pre": "pre-AO90 form", "ao": "AO90 form", "invented": "not a word in either norm", "brazil": "Brazilian form"}
    results = sorted(set(check(text, args.norm)))
    for number, kind, word, hint in results:
        print(f"line {number}: {word}  ({label[kind]})" + (f" -> {hint}" if hint else ""))
    print(f"{len(results)} finding(s)")
    return 1 if results else 0


if __name__ == "__main__":
    sys.exit(main())
