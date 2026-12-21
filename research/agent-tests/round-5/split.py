import pandas as pd,json,re,random,os,shutil,collections,pickle
R=random.Random(20261224); A='/home/claude/data/am/'; W=lambda t:len(str(t).split())
ok=lambda t:90<=W(t)<=300
n=pd.read_excel(A+'news/Data/Main experiment/real_data_final.xlsx'); I=list(range(len(n))); R.shuffle(I); dv,ts=I[:51],I[51:]
def news(ix,col,k): 
    c=[i for i in ix if ok(n.iloc[i][col])]; return [(f'news-{col}'.replace('_text',''),str(n.iloc[i][col])) for i in R.sample(c,min(k,len(c)))]
l=pd.read_parquet(A+'lus.parquet'); l=l[(l.subset!='x')&l.response.map(ok)&l.category.str.contains('euro|housing')]
def lus(m,cat,k):
    x=l[(l.model==m)&l.category.str.contains(cat)].drop_duplicates('id'); x=x.sample(min(k,len(x)),random_state=7); return [('lusopol-'+m.split('/')[1],t) for t in x.response]
p=[]
for s in open(A+'pif.jsonl'):
    try: c=json.loads(s)['conversations']
    except: continue
    if ok(c[1]['value']) and re.search(r'\b(e-?mail|carta|mensagem|convite|post|discurso|an[úu]ncio|descrição|newsletter|comunicado|texto)\b',c[0]['value'][:160],re.I): p.append(('gemma-3-27b',c[1]['value']))
R.shuffle(p)
ai,hu=pickle.load(open('/home/claude/data/c.pkl','rb')); bad=re.compile(r'cookie|©|http|www\.|\||\{|javascript|copyright|casino|porn|sex|viagra',re.I); H=[]
used={open(f'/home/claude/{d}/pt-pt/in/{f}').read()[:80] for d in('run3','run5') for f in os.listdir(f'/home/claude/{d}/pt-pt/in')}
for t in hu['pt-pt'][-2500:]:
    x='\n\n'.join(q for q in (s.strip() for s in t.split('\n')) if len(q.split())>=25 and q[-1:] in '.!?”»"')
    if ok(x) and not bad.search(x) and x[:80] not in used: H.append(('human-web',x))
R.shuffle(H); print('human pool',len(H),'gemma',len(p)); print(l.groupby(['model','category']).size().unstack())
D=news(dv,'Llama_text',6)+p[:6]+lus('utter-project/EuroLLM-22B-Instruct-2512','housing',4)+lus('carminho/AMALIA-9B-50-1225-DPO','housing',4)
D+=[('human-news',t) for _,t in news(dv,'Text',4)]+H[:4]
T=news(ts,'gpt-4o_text',8)+news(ts,'Mistral_text',8)+p[6:12]+lus('anthropic/claude-sonnet-4.6','euro',5)+lus('swiss-ai/Apertus-70B-Instruct-2509','euro',5)
T+=[('human-news',t) for _,t in news(ts,'Text',6)]+H[4:10]
for name,S,b in(('dev',D,'/home/claude/run6/dev/in'),('test',T,'/root/sealed/in')):
    shutil.rmtree(b,ignore_errors=True); os.makedirs(b); k={}
    R.shuffle(S)
    for m,t in S:
        i=f'{R.randrange(16**5):05x}'; open(f'{b}/{i}.md','w').write(str(t).strip()+'\n'); k[i]={'lang':'pt-pt','src':m}
    json.dump(k,open(f'/root/evalkey/{name}6.json','w')); print(name,len(k),collections.Counter(v['src'] for v in k.values()))
