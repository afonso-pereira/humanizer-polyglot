import pyarrow.parquet as pq, gzip, json, re, glob, zlib, collections, pickle, random
from urllib.parse import urlparse
D='data/'
L={'English':'en','Portuguese':'pt','Spanish':'es','French':'fr','German':'de','Italian':'it'}
ips=collections.Counter(); ai=collections.defaultdict(list); models=collections.Counter()
PTPT=re.compile(r'\b(facto|utilizador(?:es)?|ecrã|telemóvel|equipa|planeamento|registo|contacto|(?:estou|está|estão|estamos) a \w+r|económic[oa]s?|connosco|ficheiros?|autocarro)\b',re.I)
PTBR=re.compile(r'\b(fato|usuári[oa]s?|tela|celular|equipe|planejamento|registro|contato|(?:estou|está|estão|estamos) \w+ndo|econômic[oa]s?|conosco|arquivos?|ônibus|você)\b',re.I)
for f in sorted(glob.glob(D+'wc/*.pq')):
    pf=pq.ParquetFile(f)
    for b in pf.iter_batches(batch_size=500,columns=['model','language','conversation','hashed_ip']):
        for r in b.to_pylist():
            if r['language'] not in L: continue
            l=L[r['language']]
            if l=='en' and random.random()>.05: continue
            if ips[(l,r['hashed_ip'])]>=3: continue
            t=[m['content'] for m in r['conversation'] if m['role']=='assistant' and m.get('language')==r['language']]
            for c in t[:1]:
                if '```' in c or len(c.split())<80: continue
                ll=l
                if l=='pt':
                    a,p=len(PTPT.findall(c)),len(PTBR.findall(c)); ll='pt-pt' if a>p and a>1 else 'pt-br' if p>a else 'pt-x'
                ips[(l,r['hashed_ip'])]+=1; ai[ll].append(c); models[r['model']]+=1
hu=collections.defaultdict(list)
for l in ['en','pt','es','fr','de','it']:
    d=zlib.decompressobj(31); buf=b''
    raw=d.decompress(open(D+f'mc4/{l}.gz','rb').read())
    for line in raw.split(b'\n')[:-1]:
        try: r=json.loads(line)
        except Exception: continue
        n=len(r['text'].split())
        if n<80 or n>3000: continue
        k=l; h=urlparse(r['url']).netloc
        if l=='pt':
            if h.endswith('.pt'): k='pt-pt'
            elif h.endswith('.br'): k='pt-br'
            else: continue
        hu[k].append(r['text'])
for k in hu: random.Random(1).shuffle(hu[k]); hu[k]=hu[k][:12000]
pickle.dump((dict(ai),dict(hu)),open(D+'c.pkl','wb'))
print(models.most_common(12))
for k in sorted(set(ai)|set(hu)): print(k,'AI',len(ai.get(k,[])),sum(len(x.split()) for x in ai.get(k,[])),'HU',len(hu.get(k,[])),sum(len(x.split()) for x in hu.get(k,[])))
