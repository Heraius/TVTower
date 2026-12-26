# Auswertung der Messläufe (-stresstest-economy). Aufruf: analyse_runs.py <rundir> [<rundir> ...]
import csv, sys, statistics as st, collections, os
def rd(path):
    if not os.path.exists(path): return []
    return list(csv.DictReader(open(path,encoding='utf-8',errors='replace'),delimiter=';'))
def f(x):
    try: return float(x)
    except: return None
def pct(v,q):
    v=sorted(v); 
    if not v: return None
    i=q*(len(v)-1); lo=int(i); hi=min(lo+1,len(v)-1); return v[lo]+(v[hi]-v[lo])*(i-lo)
def eur(x): return '–' if x is None else f"{x:,.0f}".replace(',','.')
def level(rec):
    r=rec
    for i,lim in enumerate((2.5e6,5e6,12.5e6,22.5e6,35e6,50e6,70e6)):
        if r<lim: return i+1
    return 8
OUT=[]   # rows for Wirtschaftskennzahlen.csv
runs=sys.argv[1:]
allfin=[];allcon=[];allspot=[];allprod=[];allbc=[];alllic=[]
for run in runs:
    name=os.path.basename(run.rstrip('/'))
    lg=os.path.join(run,'logfiles')
    for rows,fn,dest in ((rd(lg+'/stresstest_finance.csv'),'fin',allfin),(rd(lg+'/stresstest_contracts.csv'),'con',allcon),(rd(lg+'/stresstest_spots.csv'),'spot',allspot),(rd(lg+'/stresstest_productions.csv'),'prod',allprod),(rd(lg+'/stresstest_broadcasts.csv'),'bc',allbc),(rd(lg+'/stresstest_licences.csv'),'lic',alllic)):
        for r in rows: r['run']=name; dest.append(r)
print("Läufe:",runs)
print("Finanzzeilen",len(allfin),"Verträge",len(allcon),"Spots",len(allspot),"Produktionen",len(allprod),"Ausstrahlungen",len(allbc),"Lizenzen Ende",len(alllic))
# ---------- F3-01 phases
day0={}
for r in allfin:
    k=r['run']; d=int(r['day']); day0[k]=min(day0.get(k,d),d)
inc=['income_ads','income_callerRevenue','income_sponsorshipRevenue','income_programmeLicences','income_scripts','income_stations','income_misc','income_grantedBenefits','income_balanceInterest','income_creditTaken']
exp=['expense_programmeLicences','expense_stations','expense_scripts','expense_productionstuff','expense_penalty','expense_rent','expense_news','expense_newsagencies','expense_stationfees','expense_misc','expense_creditInterest','expense_drawingCreditInterest','expense_creditRepayed']
def phase(r):
    lv=level(f(r['receivers']))
    if lv<=1: return '1 früh (Stufe 1, <2,5 Mio.)'
    if lv<=3: return '2 mittel (Stufe 2–3, 2,5–12,5 Mio.)'
    return '3 spät (Stufe ≥4, ≥12,5 Mio.)'
ph=collections.defaultdict(list)
for r in allfin:
    if int(r['day'])==day0[r['run']]: continue   # Starttag mit Startkredit/Startbonus
    ph[phase(r)].append(r)
    if f(r['money'])+0<0 or f(r['expense_drawingCreditInterest'])>0: ph['4 angeschlagen (Konto im Minus)'].append(r)
print("\n## F3-01 Phasen (Median je Sender-Tag; Startttag ausgenommen)")
cols=['money','credit','receivers']+inc+exp
print("| Kennzahl | "+" | ".join(sorted(ph))+" |")
print("|---|"+"---|"*len(ph))
print("| Sender-Tage (n) | "+" | ".join(str(len(ph[k])) for k in sorted(ph))+" |")
for c in cols:
    vals=[]
    for k in sorted(ph):
        v=[f(r[c]) for r in ph[k] if f(r[c]) is not None]
        vals.append(eur(st.median(v)) if c in('money','credit','receivers') else eur(st.mean(v)))
    print(f"| {c}{' (Median)' if c in ('money','credit','receivers') else ' (Mittel/Tag)'} | "+" | ".join(vals)+" |")
# operative profit (without credit flows)
print("| operativer Saldo/Tag (Mittel; ohne Kreditaufnahme/-tilgung) | "+" | ".join(eur(st.mean([f(r['income_total'])-f(r['income_creditTaken'])-(f(r['expense_total'])-f(r['expense_creditRepayed'])) for r in ph[k]])) for k in sorted(ph))+" |")
for k in sorted(ph):
    OUT.append(dict(scenario='PHASE '+k,source='V-TEST',n=len(ph[k]),money_median=st.median([f(r['money']) for r in ph[k]]),
        income_ads_mean=st.mean([f(r['income_ads']) for r in ph[k]]),expense_total_mean=st.mean([f(r['expense_total'])-f(r['expense_creditRepayed']) for r in ph[k]]),
        income_total_mean=st.mean([f(r['income_total'])-f(r['income_creditTaken']) for r in ph[k]])))
# per run per player trajectory
print("\n## Verlauf je Sender (alle 12 Tage = 1 Spieljahr)")
byp=collections.defaultdict(list)
for r in allfin: byp[(r['run'],r['player'])].append(r)
for k in sorted(byp):
    rs=sorted(byp[k],key=lambda r:int(r['day']))
    line=[]
    for r in rs[::12]+[rs[-1]]:
        line.append(f"T{int(r['day'])-day0[k[0]]}: Geld {eur(f(r['money']))}, Kredit {eur(f(r['credit']))}, Empf. {f(r['receivers'])/1e6:.1f} Mio., Eigenprod. {r['customProductions']}")
    print(k, " | ".join(line))
# ---------- F3-03 contracts
print("\n## F3-03 Werbeverträge (gemessen)")
bands=collections.defaultdict(list)
for c in allcon:
    bands[level(f(c['receivers']))].append(c)
print("| Reichweitenstufe | Verträge | davon gescheitert | Prämie/Vertrag Median | P10–P90 | Spots Median | Prämie je Spot Median | Prämie je 1000 Mindestzuschauer je Spot | Mindestzuschauer Median | Strafe Median (gescheitert, gezahlt) |")
for b in sorted(bands):
    v=bands[b]; ok=[c for c in v if c['result']=='finished']; fl=[c for c in v if c['result']=='failed']
    prof=[f(c['profit']) for c in ok]; spots=[f(c['spots']) for c in ok]
    pps=[f(c['profit'])/max(1,f(c['spots'])) for c in ok]
    cpm=[f(c['profit'])/max(1,f(c['spots']))/max(1,f(c['totalMinAudience'])/1000) for c in ok if f(c['fixedPrice'])==0]
    print(f"| {b} | {len(v)} | {len(fl)} ({100*len(fl)/len(v):.0f} %) | {eur(st.median(prof)) if prof else '–'} | {eur(pct(prof,.1))}–{eur(pct(prof,.9))} | {st.median(spots) if spots else '–'} | {eur(st.median(pps)) if pps else '–'} | {st.median(cpm):.1f} | {eur(st.median([f(c['minAudience']) for c in ok])) if ok else '–'} | {eur(st.median([f(c['penalty']) for c in fl])) if fl else '–'} |")
    OUT.append(dict(scenario=f'WERBUNG Stufe {b}',source='V-TEST',n=len(v),contract_profit_median=st.median(prof) if prof else None,spot_profit_median=st.median(pps) if pps else None,fail_rate=len(fl)/len(v)))
# ---------- spots and attribution
print("\n## Spots")
sc=collections.Counter(s['state'] for s in allspot)
print("Spots gesamt",len(allspot),"erfolgreich(1)",sc.get('1',0),"gescheitert(2)",sc.get('2',0), "ohne erkennbares Programm",sum(1 for s in allspot if s['programmeLicenceID']=='-1'))
# attribution method B: contract profit split over its successful spots
spots_by_contract=collections.defaultdict(list)
for s in allspot:
    if s['state']=='1': spots_by_contract[(s['run'],s['contractID'])].append(s)
attr=collections.defaultdict(float); attr_check=0.0; paid=0.0; rest=0
for c in allcon:
    if c['result']!='finished': continue
    sp=spots_by_contract.get((c['run'],c['contractID']),[])
    p=int(f(c['profit'])); paid+=p
    if not sp: continue
    n=len(sp); share=p//n; r=p-share*n; rest+=r
    for i,s in enumerate(sp):
        a=share+(r if i==n-1 else 0)
        attr[(s['run'],s['programmeLicenceID'])]+=a; attr_check+=a
print(f"Kontrollgleichung: ausgezahlt {eur(paid)} · zugeordnet {eur(attr_check)} · nicht zuordenbar (keine Spotdaten, z. B. vor Messbeginn) {eur(paid-attr_check)}")
# ---------- productions
print("\n## Eigenproduktionen (Spieler 1–4)")
own=[p for p in allprod if p['player'] in ('1','2','3','4')]
mkt=[p for p in allprod if p['player'] not in ('1','2','3','4')]
print("Spieler-Produktionen",len(own)," Firmen-Produktionen für den Markt",len(mkt))
def show(ps,label):
    if not ps: return
    print(f"| {label} | n={len(ps)} | Drehbuch {eur(st.median([f(p['scriptPrice']) for p in ps]))} | Gagen {eur(st.median([f(p['castCost']) for p in ps]))} | Produktion {eur(st.median([f(p['productionCost']) for p in ps]))} | gesamt {eur(st.median([f(p['totalCost']) for p in ps]))} | Std. {st.median([f(p['productionHours']) for p in ps])} | Qualität {st.median([f(p['quality']) for p in ps if f(p['quality']) is not None]):.2f} | Lizenzwert bei Fertigstellung {eur(st.median([f(p['licencePrice']) for p in ps if f(p['licencePrice']) is not None]))} |")
g=collections.defaultdict(list)
for p in own: g[('Episode' if p['isEpisode']=='1' else 'Einzel')+(' live' if p['isLive']=='1' else '')+f" {p['blocks']} Bl. Genre {p['genre']}"].append(p)
for k in sorted(g): show(g[k],k)
show(mkt,'Markt (Firmen, Besitzer −1)')
# ---------- per custom licence: broadcasts and attributed ad revenue
print("\n## Eigenproduktionen: Ausstrahlungen und zugeordnete Werbeerlöse (Methode B)")
bcs=collections.defaultdict(list)
for b in allbc: bcs[(b['run'],b['licenceID'])].append(b)
lic_cost={}
for p in own: lic_cost[(p['run'],p['licenceID'])]=p
rows=[]
for key,p in lic_cost.items():
    b=sorted(bcs.get(key,[]),key=lambda x:(int(x['day']),int(x['hour'])))
    cost=f(p['totalCost'])+f(p['scriptPrice'])
    a=attr.get(key,0.0)
    rows.append((p['run'],p['player'],p['title'][:28],p['blocks'],p['isEpisode'],cost,len(b),a,(b[-1]['sellPrice'] if b else p['licencePrice']), st.mean([f(x['audience']) for x in b]) if b else None))
    OUT.append(dict(scenario='EIGENPROD '+p['title'][:40],source='V-TEST',run=p['run'],player=p['player'],blocks=p['blocks'],is_episode=p['isEpisode'],
        script_price=p['scriptPrice'],cast_cost=p['castCost'],production_cost=p['productionCost'],total_cost=p['totalCost'],quality=p['quality'],
        broadcasts=len(b),attributed_ad_revenue=a,licence_value_last=(b[-1]['sellPrice'] if b else p['licencePrice']),net_cash=a-cost))
rows.sort(key=lambda r:-r[6])
print("| Lauf | Sender | Titel | Bl. | Episode | Kosten inkl. Drehbuch | Ausstrahlungen | zugeordnete Werbeprämie | Verkaufswert zuletzt | Ø Zuschauer |")
for r in rows[:40]:
    print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {eur(r[5])} | {r[6]} | {eur(r[7])} | {eur(f(r[8]))} | {eur(r[9])} |")
am=[r for r in rows if r[6]>0]
if am:
    print(f"Eigenproduktionen mit ≥1 Ausstrahlung: {len(am)}; Werbeprämie ≥ Kosten: {sum(1 for r in am if r[7]>=r[5])}; Werbeprämie + Verkaufswert ≥ Kosten: {sum(1 for r in am if r[7]+(f(r[8]) or 0)>=r[5])}")
# ---------- licences at end
if alllic:
    print("\n## Lizenzen am Ende: Eigenproduktion vs. gekauft")
    for cp in ('1','0'):
        L=[l for l in alllic if l['isCustomProduction']==cp and l['subLicences']=='0']
        if not L: continue
        print(f"{'Eigenproduktion' if cp=='1' else 'gekauft'}: n={len(L)}, Verkaufswert Median {eur(st.median([f(l['sellPrice']) for l in L]))}, qRaw Median {st.median([f(l['qualityRaw']) for l in L]):.2f}, Ausstrahlungen Median {st.median([f(l['timesBroadcasted']) for l in L])}, maxAktualität Median {st.median([f(l['maxTopicality']) for l in L]):.2f}")
# ---------- programme audience per slot type, custom vs bought
print("\n## Ausstrahlungen: Zuschauer (Median) nach Uhrzeit-Gruppe")
grp=collections.defaultdict(list)
for b in allbc:
    h=int(b['hour']); t='Prime 19–23' if 19<=h<=23 else ('Tag 6–18' if 6<=h<=18 else 'Nacht 0–5')
    grp[(t,'Eigenprod.' if b['isCustomProduction']=='1' else 'gekauft')].append(f(b['audience']) or 0)
for k in sorted(grp): print(k, "n",len(grp[k]), "Median",eur(st.median(grp[k])), "P90", eur(pct(grp[k],.9)))
# write csv
keys=['scenario','source','run','player','n','blocks','is_episode','script_price','cast_cost','production_cost','total_cost','quality','broadcasts','attributed_ad_revenue','licence_value_last','net_cash','money_median','income_ads_mean','income_total_mean','expense_total_mean','contract_profit_median','spot_profit_median','fail_rate']
out=os.environ.get('OUTCSV')
if out:
    w=csv.DictWriter(open(out,'w',newline='',encoding='utf-8'),fieldnames=keys,delimiter=';',extrasaction='ignore')
    w.writeheader()
    for r in OUT: w.writerow({k:('NA' if r.get(k) is None else (f"{r[k]:.4f}" if isinstance(r.get(k),float) else r.get(k,'NA'))) for k in keys})
    print("CSV:",out)
