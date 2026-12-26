# Kandidaten Drehbuch-Schreibpreis (nur Vorschlag, keine Freigabe). R,S,P in 0..1
import csv,math
def beautiful100(v): return int(math.floor(v/100)*100)
GENRE={'Action':(0.5,0.2,0.3),'Komödie':(0.5,0.2,0.3),'Drama':(0.5,0.3,0.2),'Dokumentation':(0.2,0.5,0.3),'Krimi':(0.3,0.4,0.3)}
def W(R,S,g):
    o,r,s=GENRE[g]; return (r*R+s*S)/(r+s)
def v1(B,R,S,P,g):  # quadratisch, Anker W=0.5 -> 1.0
    w=W(R,S,g); return B*(0.4+2.4*w*w)*(0.9+0.2*P)
def v2(B,R,S,P,g):  # linear bis 0.7, danach steile Grenzkosten
    w=W(R,S,g); return B*(0.5+1.0*w+6.0*max(0,w-0.7)**2)*(0.9+0.2*P)
def v3(B,R,S,P,g):  # Potenzkurve an Agentur angelehnt
    w=W(R,S,g); return B*(max(w,0.05)/0.5)**1.6*(0.9+0.2*P)
B=225000
cases=[(.25,.25,.25),(.5,.5,.5),(.75,.75,.75),(.8,.8,.8),(.9,.9,.9),(1,1,1),(.9,.5,.7),(.5,.9,.7)]
rows=[]
print("Basis 225.000 (2-Block-Film, Median Agentur bei Werten um 50 %). Genre Action (Ergebnis 0,5 / Kritik 0,2 / Tempo 0,3).")
print("| Kritik/Tempo/Potenzial | W (genregewichtet) | V1 quadratisch | V2 knickend ab 0,7 | V3 Potenz 1,6 | max. Anteil Rohqualität aus Wünschen |")
for R,S,P in cases:
    g='Action'; w=W(R,S,g); o,r,s=GENRE[g]
    share=r*R+s*S
    a,b,c=v1(B,R,S,P,g),v2(B,R,S,P,g),v3(B,R,S,P,g)
    rows.append(['Action',R,S,P,round(w,3),beautiful100(a),beautiful100(b),beautiful100(c),round(share,3)])
    print(f"| {int(R*100)}/{int(S*100)}/{int(P*100)} | {w:.3f} | {beautiful100(a):,} | {beautiful100(b):,} | {beautiful100(c):,} | {share:.2f} von max. 0,50 |".replace(',','.'))
print("\nGrenzkosten 80→90→100 (alle drei Werte gleich):")
for name,fn in (('V1',v1),('V2',v2),('V3',v3)):
    p=[fn(B,x,x,x,'Action') for x in (.8,.9,1.0)]
    print(f"{name}: 80→90 +{p[1]-p[0]:,.0f}  90→100 +{p[2]-p[1]:,.0f}".replace(',','.'))
print("\nSpezialisierung je Genre (90/50/70 vs 50/90/70), Variante V2:")
for g in GENRE:
    a=v2(B,.9,.5,.7,g); b=v2(B,.5,.9,.7,g)
    print(f"{g}: Kritik-lastig {a:,.0f} · Tempo-lastig {b:,.0f}".replace(',','.'))
w=csv.writer(open('/home/claude/ext001/h3/preisvarianten.csv','w',newline=''),delimiter=';')
w.writerow(['genre','review','speed','potential','W','V1','V2','V3','wish_quality_share'])
w.writerows(rows)
