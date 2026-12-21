import sys,re,glob,collections
sys.path.insert(0,'skills/humanizer-polyglot/scripts')
import check_portuguese as c
from spylls.hunspell import Dictionary as D
b='data/preao/'
pre=D.from_files(b+'hunspell-pt_PT-preao-20251001/pt_PT-preao'); ao=D.from_files(b+'hunspell-pt_PT-20251001/pt_PT')
import functools
P=functools.lru_cache(None)(pre.lookup);A=functools.lru_cache(None)(ao.lookup)
def rd(f):
    x=open(f,'rb').read()
    try:return x.decode('utf8')
    except:return x.decode('latin1')
eu=' '.join(rd(f) for f in glob.glob('data/europarl/europarl_raw/portuguese/*'))
import pickle; ai,hu=pickle.load(open('data/c.pkl','rb')); web=' '.join(hu['pt-pt'])
W=lambda t:collections.Counter(w.lower() for w in re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*",t))
for name,t in(('europarl',eu),('web.pt',web)):
    w={k:v for k,v in W(t).items() if v>=3}
    old={k:v for k,v in w.items() if P(k) and not A(k)}; new={k:v for k,v in w.items() if A(k) and not P(k)}
    hit=lambda rx,k: bool(rx.fullmatch(k))
    for lab,S,rx in(('pre-only',old,c.PRE_RX),('ao-only',new,c.AO_RX)):
        tot=sum(S.values()); got=sum(v for k,v in S.items() if hit(rx,k))
        print(name,lab,'types',len(S),'tokens',tot,'recall %.1f%%'%(100*got/max(tot,1)),'missed',[k for k,v in sorted(S.items(),key=lambda x:-x[1]) if not hit(rx,k)][:45])
    fp=[(k,v) for k,v in w.items() if hit(c.PRE_RX,k) and A(k)]; fa=[(k,v) for k,v in w.items() if hit(c.AO_RX,k) and P(k)]
    print(name,'false pre',sorted(fp,key=lambda x:-x[1])[:25],'\n   false ao',sorted(fa,key=lambda x:-x[1])[:25]); 
    print('   hyper',[(k,v) for k,v in w.items() if c.HYPER_RX.fullmatch(k)][:20])
sug=[(k,c.respell(k,c.AO_STEMS)) for k in new if c.AO_RX.fullmatch(k)]
print('bad suggestions ao->pre',[s for s in sug if not s[1] or not P(s[1].lower())][:30],len(sug))
