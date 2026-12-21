import pickle,re,collections,math,sys
ai,hu=pickle.load(open('data/c.pkl','rb'))
ai['pt']=ai['pt-br']+ai['pt-x']+ai['pt-pt']; hu['pt']=hu['pt-br'][:6000]+hu['pt-pt']
tok=re.compile(r"[^\W\d_]+(?:['’-][^\W\d_]+)*")
def df(ts,n):
    c=collections.Counter()
    for t in ts:
        w=[x.lower() for x in tok.findall(t)]
        c.update({' '.join(w[i:i+n]) for i in range(len(w)-n+1)})
    return c
for l in ['pt','es','fr','de','it']:
    A,H=ai[l],hu[l][:8000]; print('\n##',l,len(A),len(H))
    for n in (1,3):
        a,h=df(A,n),df(H,n); out=[]
        for g,c in a.items():
            p=c/len(A)
            if p<(.05 if n==1 else .015): continue
            q=(h[g]+.5)/len(H); out.append((p/q,g,p))
        out.sort(reverse=True)
        print(n,'; '.join(f'{g} {100*p:.0f}%x{r:.0f}' for r,g,p in out[:70]))
