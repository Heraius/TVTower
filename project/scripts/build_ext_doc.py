import re
P='/home/claude/tvtower/project/'
backlog=open(P+'FEATURE_BACKLOG.md',encoding='utf-8').read()
master=open(P+'PROJECT_MASTER.md',encoding='utf-8').read().split('\n')
start=[i for i,l in enumerate(master) if l.startswith('# 11.')][0]
end=[i for i,l in enumerate(master) if l.startswith('# 12.')][0]
ch=master[start:end]
# drop chapter title and duplicate EXT-001 heading
ch=[l for l in ch[1:] if not l.startswith('## EXT-001')]
ext001='\n'.join(ch).strip()
def demote(t,n=1):
    out=[];inside=False
    for l in t.split('\n'):
        if l.startswith('```'): inside=not inside
        elif not inside and l.startswith('#'): l='#'*n+l
        out.append(l)
    return '\n'.join(out)
overview=[]
entries=[e.strip() for e in re.split(r'(?m)^(?=## EXT-)', backlog) if e.startswith('## EXT-')]
status={
'EXT-001':'Konzeptidee, keine Umsetzungsfreigabe','EXT-002':'Idee, Grafik durch ChatGPT','EXT-003':'Idee',
'EXT-004':'Fabian brainstormt mit ChatGPT (Briefing im Anhang A)','EXT-005':'notiert, Umsetzung später (Briefing im Anhang B)',
'EXT-006':'Idee, später mit EXT-005 (Briefing im Anhang B)','EXT-007':'**eingebaut**','EXT-008':'**eingebaut**',
'EXT-009':'Gestaltung durch ChatGPT','EXT-010':'Ideensammlung, Entscheidung Fabian','EXT-011':'Entscheidung Fabian',
'EXT-012':'Textentwurf durch Claude','EXT-013':'Fabian arbeitet Details mit ChatGPT aus (Briefing im Anhang C)',
'EXT-014':'Konzeptidee (Konzept im Anhang D)','EXT-015':'Konzeptidee (Konzept im Anhang D)','EXT-016':'Konzeptidee (Konzept im Anhang D)','EXT-017':'aufgenommen, Umsetzung nach Freigabe'}
rows=[]
for e in entries:
    head=e.split('\n',1)[0][3:]
    nr=head[:7]; title=re.sub(r'\s*\((Wunsch|Idee|Fabian|Ideensammlung).*?\)\s*$','',head[10:]).strip()
    rows.append(f'| {nr} | {title} | {status.get(nr,"")} |')
last=entries[-1][3:10]
out=[f"""# TVTower – Personal Edition: Alle Erweiterungen (EXT-001 bis {last})

**Stand:** 26.12.2026 · **Für:** ChatGPT (Game Design und Grafik) · **Von:** Claude (technischer Hauptentwickler) über Fabian (Projektleiter)

## Hinweise für ChatGPT

- Diese Datei ist eine **Gesamtübersicht** aller geplanten Erweiterungen, damit du das große Ganze kennst. **Gearbeitet wird pro Chat immer nur an einem Thema**, das Fabian dir nennt.
- Ausführliche **Briefings bzw. Konzepte** mit Aufgaben stehen im Anhang: **A** EXT-004 (Pay-TV/VoD), **B** EXT-005/006 (Kult und Anlass-Programme), **C** EXT-013 (Prime-Tage), **D** EXT-014 bis 016 (Charakterlevel, Senderlevel, Forschung).
- Technische Angaben (Dateinamen, Code-Stellen, Kürzel wie **[V]** = von Claude im Code geprüft, **[H]** = Vermutung) sind Notizen für Claude. Du kannst sie überspringen.
- **Vorhandene Oberfläche nutzen:** Neue Fenster baut Claude aus den vorhandenen GUI-Bausteinen des Spiels (Fensterrahmen, Knöpfe, Listen, Regler, Tabs, Tooltips). Rahmen und Farben musst du also **nicht neu zeichnen**. Neu gestaltet werden nur Inhalte wie Symbole, Hintergrundbilder oder Illustrationen. Vorlagen: `res/gfx/gui/gui.png` (Standard-Bausteine), `res/gfx/misc/datasheet_general.png` (Datenblätter/Tooltips), `res/gfx/<raum>/screen_<raum>_elements.png` (Raumelemente).
- Grundregeln des Projekts: Stabilität geht vor neuen Funktionen. Änderungen am Balancing (Quoten, Preise, Qualität) entscheidet Fabian. Kein Programmcode von dir, Claude setzt um. Neue Grafiken brauchen eine klare Lizenz (eigene Motive, keine geschützten Figuren oder Filmbilder).

## Übersicht

| Nr. | Thema | Stand |
|---|---|---|
"""+'\n'.join(rows)+"\n\n---\n\n# Teil 1: Die Erweiterungen im Einzelnen\n"]
for e in entries:
    if e.startswith('## EXT-001'):
        out.append("## EXT-001 – Drehbuchautorenbüro\n\n(Aus dem Masterprotokoll, Kapitel 11)\n\n"+demote(ext001))
    else:
        out.append(e)
out.append("---\n\n# Teil 2: Briefings und Konzepte (Anhang)\n")
for f,title in [('EXT-004_PayTV_VoD_Briefing.md','Anhang A'),('EXT-005-006_Kult_Anlass_Briefing.md','Anhang B'),('EXT-013_PrimeTage_Briefing.md','Anhang C'),('EXT-014-016_Level_Forschung_Briefing.md','Anhang D')]:
    t=open(P+f,encoding='utf-8').read().strip()
    first,rest=t.split('\n',1)
    name=first.lstrip('# ').strip()
    if f.startswith('EXT-014'):
        name='Konzept EXT-014 bis EXT-016: Charakter, Sender und Forschung'
        rest=rest.split('\n',1)[1]
    out.append("## "+title+": "+name+"\n"+demote(rest,1))
open(P+'TVTower_Erweiterungen.md','w',encoding='utf-8').write('\n\n'.join(out)+'\n')
