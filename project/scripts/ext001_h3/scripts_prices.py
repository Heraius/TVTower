import xml.etree.ElementTree as ET, statistics as st, collections, sys, csv
import glob
files=glob.glob('/home/claude/tvtower/res/database/Default/database_scripts.xml')+sorted(glob.glob('/home/claude/tvtower/res/database/Default/user/*.xml'))
def ev(lo,hi,slope):
    b=slope/100.0
    if lo==hi: return lo
    if b<0.5: k=(2*b)**0.5; return hi-(hi-lo)/(k+1)
    k=(2-2*b)**0.5; return lo+(hi-lo)/(k+1)
def rng(el,name,default=None):
    e=el.find(name)
    if e is None: return default
    if e.get('value') is not None and e.get('min') is None:
        v=float(e.get('value')); return (v,v,50.0)
    return (float(e.get('min',0)),float(e.get('max',e.get('min',0))),float(e.get('slope',50)))
prod={'1':'Film','2':'Serie','3':'Show','4':'Reportage','5':'Werbung','6':'Event','7':'Sonstiges'}
rows=[]
def handle(t,parent=None):
    kids=t.find('children')
    kidlist=kids.findall('scripttemplate') if kids is not None else []
    p=rng(t,'price'); b=rng(t,'blocks')
    jobs=t.find('jobs'); req=opt=0
    if jobs is not None:
        for j in jobs.findall('job'):
            if j.get('required','0')=='1': req+=1
            else: opt+=1
    d=t.find('data'); flags=int(d.get('flags','0')) if d is not None and d.get('flags','').isdigit() else 0
    vals={k:rng(t,k) for k in ('outcome','review','speed','potential')}
    return dict(guid=t.get('guid'),product=prod.get(t.get('product'),t.get('product')),lt=t.get('licence_type'),
        price=p,blocks=b,req=req,opt=opt,live=flags&1,kids=kidlist,vals=vals,genre=(t.find('genres').get('maingenre') if t.find('genres') is not None else ''))
out=[]
conts=[]
for f in files:
    try: root=ET.parse(f).getroot()
    except Exception as e: print('skip',f,e); continue
    conts+=list(root.iter('scripttemplates'))
for t in [x for c in conts for x in c.findall('scripttemplate')]:
    r=handle(t)
    if r['kids']:
        kp=[]; 
        for k in r['kids']:
            kr=handle(k); kp.append(kr)
        n=len(kp)
        prices=[ev(*k['price']) if k['price'] else (ev(*r['price']) if r['price'] else None) for k in kp]
        if None in prices: total=None
        else: total=0.75*sum(prices)
        r['episodes']=n; r['ev']=total; r['evPerEp']= total/n if total else None
        bb=kp[0]['blocks'] or r['blocks']
    else:
        r['episodes']=0; r['ev']=ev(*r['price']) if r['price'] else None
        bb=r['blocks']
    r['bmid']=(bb[0]+bb[1])/2 if bb else None
    out.append(r)
def pct(v,q):
    v=sorted(v); i=q*(len(v)-1); lo=int(i); hi=min(lo+1,len(v)-1); return v[lo]+(v[hi]-v[lo])*(i-lo)
w=csv.writer(open('/home/claude/ext001/h3/scripttemplates_prices.csv','w',newline=''),delimiter=';')
w.writerow(['guid','format','live','maingenre','episodes','blocks_min','blocks_max','roles_required','roles_optional','price_min','price_max','price_slope','price_expected','outcome_mid','review_mid','speed_mid','potential_mid'])
for r in out:
    p=r['price'] or ('','','')
    b=r['blocks'] or ('','','')
    m={k:((v[0]+v[1])/2 if v else '') for k,v in r['vals'].items()}
    w.writerow([r['guid'],r['product'],r['live'],r['genre'],r['episodes'],b[0],b[1],r['req'],r['opt'],p[0],p[1],p[2],round(r['ev']) if r['ev'] else '',m['outcome'],m['review'],m['speed'],m['potential']])
print("Vorlagen oberste Ebene:",len(out))
groups=collections.defaultdict(list)
for r in out:
    if r['ev'] is None: continue
    key=r['product']+(' (live)' if r['live'] else '')
    groups[key].append(r)
print("| Format | n | min | P25 | Median | P75 | P90 | max | Median je Block | Median je Folge |")
for k,v in sorted(groups.items(),key=lambda x:-len(x[1])):
    e=[r['ev'] for r in v]
    pb=[r['ev']/r['bmid']/(r['episodes'] or 1) for r in v if r['bmid']]
    pe=[r['evPerEp'] for r in v if r.get('evPerEp')]
    f=lambda x:f"{x:,.0f}".replace(',','.')
    print(f"| {k} | {len(v)} | {f(min(e))} | {f(pct(e,.25))} | {f(st.median(e))} | {f(pct(e,.75))} | {f(pct(e,.9))} | {f(max(e))} | {f(st.median(pb)) if pb else '–'} | {f(st.median(pe)) if pe else '–'} |")
# correlations with price for films
import math
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); sa=math.sqrt(sum((x-ma)**2 for x in a)); sb=math.sqrt(sum((x-mb)**2 for x in b)); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sa*sb) if sa and sb else float('nan')
for k in ('Film','Serie','Show'):
    v=[r for r in groups.get(k,[]) if all(r['vals'][q] for q in ('outcome','review','speed','potential'))]
    if len(v)<5: continue
    e=[r['ev'] for r in v]
    print(k, "n=",len(v), " Korrelation Preis mit:", ", ".join(f"{q} {corr(e,[(r['vals'][q][0]+r['vals'][q][1])/2 for r in v]):+.2f}" for q in ('outcome','review','speed','potential')),
      f" Blöcke {corr(e,[r['bmid'] for r in v]):+.2f}", f" Rollen {corr(e,[r['req']+r['opt'] for r in v]):+.2f}")
