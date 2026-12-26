import csv,collections,statistics as st,sys,os
def rd(p): return list(csv.DictReader(open(p,encoding='utf-8',errors='replace'),delimiter=';'))
def eur(x): return f"{x:,.0f}".replace(',','.')
def level(r):
    for i,l in enumerate((2.5e6,5e6,12.5e6,22.5e6,35e6,50e6,70e6)):
        if r<l: return i+1
    return 8
spots=[];con=[];bc=[];prod=[]
for run in sys.argv[1:]:
    lg=run+'/logfiles/'
    for s in rd(lg+'stresstest_spots.csv'): s['run']=run; spots.append(s)
    for c in rd(lg+'stresstest_contracts.csv'): c['run']=run; con.append(c)
    for b in rd(lg+'stresstest_broadcasts.csv'): b['run']=run; bc.append(b)
    for p in rd(lg+'stresstest_productions.csv'): p['run']=run; prod.append(p)
# share per spot
byc=collections.defaultdict(list)
for s in spots:
    if s['state']=='1': byc[(s['run'],s['contractID'])].append(s)
share={}
for c in con:
    if c['result']!='finished': continue
    sp=byc.get((c['run'],c['contractID']),[]); n=len(sp)
    if not n: continue
    p=int(float(c['profit'])); a=p//n; r=p-a*n
    for i,s in enumerate(sp): s['share']=a+(r if i==n-1 else 0)
# premium per spot-hour: custom vs bought, by reach level & time group
recv={}
for b in bc: recv[(b['run'],b['day'],b['player'])]=float(b['receivers'])
g=collections.defaultdict(list)
for s in spots:
    if 'share' not in s: continue
    h=int(s['hour']); t='Prime 19–23' if 19<=h<=23 else ('Tag 6–18' if 6<=h<=18 else 'Nacht 0–5')
    lv=level(recv.get((s['run'],s['day'],s['player']),1e6))
    band='Stufe 1–2' if lv<=2 else ('Stufe 3–4' if lv<=4 else 'Stufe 5+')
    g[(band,t,'Eigenprod.' if s['programmeIsCustomProduction']=='1' else 'gekauft')].append(s['share'])
print("| Reichweite | Uhrzeit | Programm | Spots | zugeordnete Prämie je Spot (Median) | Mittel |")
for k in sorted(g):
    v=g[k]; print(f"| {k[0]} | {k[1]} | {k[2]} | {len(v)} | {eur(st.median(v))} | {eur(st.mean(v))} |")
# amortisation by broadcast index for custom productions
cost={(p['run'],p['licenceID']):float(p['totalCost'])+float(p['scriptPrice']) for p in prod if p['player'] in '1234'}
starts=collections.defaultdict(list)
for b in bc:
    if b['isCustomProduction']=='1': starts[(b['run'],b['licenceID'])].append((int(b['day']),int(b['hour'])))
cum=collections.defaultdict(lambda: collections.defaultdict(float))
for s in spots:
    key=(s['run'],s['programmeLicenceID'])
    if key not in cost or 'share' not in s: continue
    t=(int(s['day']),int(s['hour'])); idx=0
    for i,st_ in enumerate(sorted(starts.get(key,[]))):
        if st_<=t: idx=i+1
    cum[key][max(1,idx)]+=s['share']
res=collections.Counter(); examples={}
nb=collections.Counter()
for key,c in cost.items():
    n=len(starts.get(key,[])); nb[min(n,6)]+=1
    total=0; when=None
    for i in range(1,max(n,1)+1):
        total+=cum[key].get(i,0)
        if when is None and total>=c: when=i
    cat='nie (bis Laufende)' if when is None else (f'{when}. Ausstrahlung' if when<=5 else '>5.')
    if n==0: cat='nicht gesendet'
    res[cat]+=1; examples.setdefault(cat,(key,c,total,n))
print("\nAusstrahlungen je Eigenproduktion bis Laufende:",dict(sorted(nb.items())))
print("Amortisation nur durch zugeordnete Werbeprämie (Variante B, ohne Gemeinkosten):")
for k,v in sorted(res.items()): 
    key,c,t,n=examples[k]
    print(f"- {k}: {v} Produktionen; Beispiel Lauf {os.path.basename(key[0])} Lizenz {key[1]}: Kosten {eur(c)}, zugeordnet {eur(t)}, Ausstrahlungen {n}")
# opportunity-adjusted: subtract median premium of bought programmes in same band/time
med={k:st.median(v) for k,v in g.items()}
inc=collections.defaultdict(float); raw=collections.defaultdict(float)
for s in spots:
    key=(s['run'],s['programmeLicenceID'])
    if key not in cost or 'share' not in s: continue
    h=int(s['hour']); t='Prime 19–23' if 19<=h<=23 else ('Tag 6–18' if 6<=h<=18 else 'Nacht 0–5')
    lv=level(recv.get((s['run'],s['day'],s['player']),1e6)); band='Stufe 1–2' if lv<=2 else ('Stufe 3–4' if lv<=4 else 'Stufe 5+')
    inc[key]+=s['share']-med.get((band,t,'gekauft'),0); raw[key]+=s['share']
pos=sum(1 for k in cost if inc[k]>=cost[k]); 
print(f"\nMit Opportunitätsabzug (Median-Prämie gekaufter Programme im selben Sendeplatz): Mehrerlös ≥ Kosten bei {pos} von {len(cost)} Eigenproduktionen; Mehrerlös Median {eur(st.median([inc[k] for k in cost]))}, Kosten Median {eur(st.median(cost.values()))}, Rohzuordnung Median {eur(st.median([raw[k] for k in cost]))}")
