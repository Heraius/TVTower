# Reproduzierbare Nachrechnung der TVTower-Kostenformeln (Stand Commit ae04c8a)
# Quellen: game.person.bmx GetBaseFee, game.person.base.bmx GetBaseFee,
# game.production.productioncompany.base.bmx GetFee/GetFocusPointsAtLevel,
# game.production.productionconcept.bmx GetProductionCost, game.programme.programmedata.bmx GetPrice,
# game.programme.programmelicence.bmx GetPriceForPlayer/GetAudienceReachLevelPriceMod, basefunctions.bmx RoundToBeautifulValue
import math, csv, sys
def beautiful(v):
    a=abs(v)
    if a==0: return 0
    for lim,val in ((25,25),(50,50),(75,75),(100,100)):
        if a<=lim: return val
    for lim,step in ((1000,100),(5000,250),(10000,500),(50000,1000),(100000,5000),(500000,10000),(1000000,25000),(5000000,100000),(10000000,250000),(20000000,500000)):
        if a<=lim: return math.ceil(a/step)*step
    return math.ceil(a/1e6)*1e6
def eur(x): return f"{x:,.0f}".replace(",",".")
AMATEUR={'actor':7000,'support':3000,'host':2500,'director':6000,'writer':3000,'musician':3500,'reporter':2500,'guest':1000}
def fee_amateur(job,blocks):
    return beautiful(AMATEUR[job]*(0.25+0.75*blocks))
CELEB={'actor':(11000,38000),'support':(6500,14000),'host':(3500,18500),'director':(13500,22500),'reporter':(4000,6500),'guest':(3500,9000)}
def fee_celeb(job,blocks,attr=0.5,fame=0.5,scand=0.2,xp=0.5,sym=0.0,pm=1.0):
    base,dyn=CELEB[job]
    if job in('actor','support','host'):
        am=4*attr*(1+0.8*fame+0.2*scand); smax=0.25; xpk=1.2
    elif job=='director':
        am=(2+1+1.5+0.75)*attr*(1+1.1*fame+0.1*scand); smax=0.25; xpk=1.2
    elif job=='reporter':
        am=(1.5+0.5+2+0.5)*attr*(1+0.4*fame+0.1*scand); smax=0.5; xpk=1.2
    elif job=='guest':
        am=(0.6+0.6+0.5)*attr*(1+2*fame+0.5*scand); smax=0.5; xpk=0.75
    xpmod=1+xpk*xp; symmod=1-smax*sym
    e=xp
    if job=='guest': e=0.4*xp+0.4*fame+0.2*scand
    factor=math.sin(math.radians(e*180-90))+1
    f=base+dyn*xpmod*symmod*pm*factor
    return beautiful(f*(0.25+0.75*blocks))
def company_fee(blocks,xp=0.0,sym=0.0,pm=1.0,limited=False):
    bm=0.7+0.3*blocks if limited else 0.3+0.7*blocks
    xpmod=1+100*xp
    return (1-0.5*sym)*pm*(20000+math.floor(int(10000*xpmod)/100)*100)*bm
def focus_points_at_level(level):
    level=max(1,level); r=0
    if level>0: r+=min(5,level)*8
    if level>5: r+=min(5,level-5)*6
    if level>10: r+=min(5,level-10)*4
    if level>15: r+=min(5,level-15)*2
    return math.floor(r*(60-2)/100.0)+2
def focus_cost(blocks,points_per_cat):
    base={1:750,2:1000,3:1150}.get(blocks,1200)
    return sum(sum(base*2**i for i in range(p)) for p in points_per_cat)
def licence_value(q,blocks,movie=True,reach_level=1,live=False,paid=False):
    maxT=1.0
    pm=q*(0.10+0.90*maxT**2)
    pm*=1.35*1.30*1.25
    hq=0.40*q+0.60*(q+(q**0.5*0.3))**4
    ht=0.30*maxT+0.70*maxT**4
    pm*=ht*hq
    if paid: pm*=1.30
    if live: pm*=1.20
    v=(25000+2400000*pm) if movie else (15000+1600000*pm)
    v*=blocks*0.92**(blocks-1)
    v*=(1.3**max(0,reach_level-1))/2
    return beautiful(v)
if __name__=='__main__':
    print("== Schwerpunktkosten je Kategorie (Punkte 1..10), Summe je Kategorie ==")
    print("| Punkte in EINER Kategorie | 1 Block | 2 Blöcke | 3 Blöcke | ab 4 Blöcke |")
    for p in range(1,11):
        print(f"| {p} | "+" | ".join(f"{focus_cost(b,[p]):,}".replace(',','.') for b in (1,2,3,4))+" |")
    print("\n== Verfügbare Schwerpunktpunkte je Firmenstufe ==")
    print(", ".join(f"Stufe {l}: {focus_points_at_level(l)}" for l in (1,2,3,5,8,10,15,20)))
    print("\n== Gleiche Punktzahl, verteilt vs. gebündelt (2 Blöcke) ==")
    for pts,dist in ((6,[1]*6),(6,[3,3]),(6,[6]),(12,[2]*6),(12,[4,4,4]),(24,[4]*6),(24,[6,6,6,6]),(42,[7]*6),(60,[10]*6)):
        print(f"{pts} Punkte {dist}: {focus_cost(2,dist):,}".replace(',','.'))
    print("\n== Gagen-Beispiele je Block-Faktor (Darsteller) ==")
    for b in (1,2,3,4,6):
        print(f"{b} Bl.: Laie {fee_amateur('actor',b):,} | Prominent xp0 {fee_celeb('actor',b,xp=0):,} | xp25% {fee_celeb('actor',b,xp=0.25):,} | xp50% {fee_celeb('actor',b,xp=0.5):,} | xp100% {fee_celeb('actor',b,xp=1.0):,}".replace(',','.'))
    print("\n== Firmenhonorar (ohne Sympathie) ==")
    for b in (1,2,3,4,6):
        print(f"{b} Bl.: xp0 {company_fee(b):,.0f} | xp25% {company_fee(b,0.25):,.0f} | xp50% {company_fee(b,0.5):,.0f} | xp100% {company_fee(b,1.0):,.0f} | live-begrenzt xp0 {company_fee(b,0,limited=True):,.0f}".replace(',','.'))
    print("\n== Lizenzwert einer frischen Eigenproduktion (Reichweitenstufe 1 / 3 / 5) ==")
    for q in (0.2,0.35,0.5,0.65,0.8):
        print(f"Q {q:.2f}: Film 1 Bl. "+"/".join(f"{licence_value(q,1,True,L):,}" for L in (1,3,5))+" | Film 2 Bl. "+"/".join(f"{licence_value(q,2,True,L):,}" for L in (1,3,5))+" | Show 1 Bl. "+"/".join(f"{licence_value(q,1,False,L):,}" for L in (1,3,5)).replace(',','.'))

# ===== 12 reproduzierbare Testprojekte (nur Kosten; Formeln wie oben) =====
PROJECTS=[
 ('P01','1-Block-Komödie (Film)',1,True,False,False,['director','actor','actor','support','support']),
 ('P02','2-Block-Actionfilm',2,True,False,False,['director','actor','actor','actor','support','support','support']),
 ('P03','4-Block-Monumentalfilm',4,True,False,False,['director']+['actor']*4+['support']*6),
 ('P04','6-Block-Monumentalfilm',6,True,False,False,['director']+['actor']*4+['support']*6),
 ('P05','Dokumentation 1 Block',1,False,False,False,['director','reporter']),
 ('P06','Serie 1 Block, je Folge (×3)',1,False,False,False,['director','actor','actor','support','support']),
 ('P07','Serie 3 Blöcke, je Folge (×3)',3,False,False,False,['director','actor','actor','support','support']),
 ('P08','Aufgezeichnete Show 1 Block',1,False,False,False,['host','guest','guest']),
 ('P09','Live-Show 1 Block',1,False,True,False,['host','guest','guest']),
 ('P10','Live-Event 2 Blöcke (Ausstrahlungsgrenze 1)',2,False,True,True,['host','reporter']),
 ('P11','Reportage 1 Block',1,False,False,False,['director','reporter']),
 ('P12','1-Block-Call-in (PAID)',1,False,True,False,['host']),
]
VARIANTS={
 'schwach':dict(cast='amateur',company_xp=0.0,level=1),
 'gut':dict(cast='celeb',xp=0.25,attr=0.5,fame=0.4,company_xp=0.05,level=5),
 'stark':dict(cast='celeb',xp=0.5,attr=0.6,fame=0.6,company_xp=0.15,level=10),
}
def spread(points,cats=6):
    base=[points//cats]*cats
    for i in range(points%cats): base[i]+=1
    return base
def project_costs(p,v):
    pid,name,b,movie,live,limited,jobs=p
    V=VARIANTS[v]
    if V['cast']=='amateur': cast=sum(fee_amateur(j if j!='host' else 'host',b) for j in jobs)
    else: cast=sum(fee_celeb(j,b,attr=V['attr'],fame=V['fame'],xp=V['xp']) for j in jobs)
    comp=company_fee(b,V['company_xp'],limited=limited)
    pts=focus_points_at_level(V['level'])
    foc=focus_cost(b,spread(pts))
    return cast,comp,foc,pts
if __name__=='__main__' and '--projects' in sys.argv:
    w=csv.writer(open('/home/claude/ext001/h3/projekte_kosten.csv','w',newline=''),delimiter=';')
    w.writerow(['scenario_id','format','variant','blocks','live','cast_cost','company_fee','focus_points','focus_cost','production_total','deposit_10pct','source'])
    print("\n| Projekt | Variante | Gagen | Firma | Schwerpunkte (Punkte) | Produktion gesamt | Anzahlung |")
    for p in PROJECTS:
        for v in VARIANTS:
            c,co,fo,pts=project_costs(p,v); tot=c+co+fo
            w.writerow([p[0],p[1],v,p[2],int(p[4]),c,round(co),pts,fo,round(tot),int(0.1*tot),'berechnet aus V-CODE-Formeln'])
            print(f"| {p[0]} {p[1]} | {v} | {eur(c)} | {eur(co)} | {eur(fo)} ({pts}) | {eur(tot)} | {eur(0.1*tot)} |")
def eur(x): return f"{x:,.0f}".replace(',','.')
