import pickle,re,collections
ai,hu=pickle.load(open('data/c.pkl','rb'))
P,B=hu['pt-pt'],hu['pt-br'][:6000]
A=ai['pt-br']+ai['pt-x']+ai['pt-pt']
T={'estar a + inf':r'\best(?:ou|á|ás|ão|amos|ava|avam) a \w+[aei]r\b','estar + gerund':r'\best(?:ou|á|ão|amos|ava|avam) \w+ndo\b','sentence-initial proclisis':r'(?:^|[.!?]\s+)(?:Me|Te|Se|Nos|Lhe) (?:\w+ou|\w+a|\w+e|\w+m)\b','enclisis -se/-lhe/-nos':r'\w+-(?:se|lhe|lhes|nos|me|te|o|a|os|as)\b','mesoclisis':r'\w+[aei]r-(?:se|lhe|me|te|nos|lo|la|lho)-(?:á|ão|ia|iam|emos|ei)\b','você(s)':r'\bvocês?\b','por favor':r'\bpor favor\b','gerund clause ", Xndo"':r', \w+(?:a|e|i)ndo\b','a gente':r'\ba gente\b','article+possessive "a sua"':r'\b(?:o|a|os|as) (?:seu|sua|seus|suas|nosso|nossa|meu|minha)\b','no início adv: "Pra"':r'\bpra\b','pre-AO cç/ct':r'\b(?:acç|direcç|selecç|project|actual|objectiv|efect|director)\w*','AO':r'\b(?:ação|ações|direção|seleção|projeto|atual|objetivo|efeito|diretor)\w*','«»':'«','em dash':'—','en dash':' – ','R/€ before':r'€ ?\d','€ after':r'\d ?€'}
def rate(ts,rx):
    ts=[' '.join(t.split()[:400]) for t in ts]; r=re.compile(rx,0 if 'Me|Te' in rx else re.I); return 100*sum(1 for t in ts if r.search(t))/len(ts)
print('feature | .pt | .br | AI pt')
for k,v in T.items(): print(f'{k}: {rate(P,v):.1f} | {rate(B,v):.1f} | {rate(A,v):.1f}')
def df(ts):
    c=collections.Counter()
    for t in ts: c.update({w.lower() for w in re.findall(r"[^\W\d_]+",t)})
    return c
p,b=df(P),df(B)
o=sorted(((c/len(P))/((b[w]+1)/len(B)),w,c) for w,c in p.items() if c>=45)[::-1]; print('PT:',' '.join(w for _,w,_ in o[:130]))
o=sorted(((c/len(B))/((p[w]+1)/len(P)),w,c) for w,c in b.items() if c>=90)[::-1]; print('BR:',' '.join(w for _,w,_ in o[:150]))
