"""Narratives v2 for the explorer (26 Nov 2026, Amit: "i like it. please continue to N2 to N6").
v1 had N1 only (style check). v2 = N1 unchanged + N2-N6, text from the Doc "Aim 1: meeting-point check and UVB crosstalk
narratives" (https://claude.ai/artifact/7pHWKzYvU2Y1udgHA9nMfp, 26 Nov). Every UV number shown, in the panel AND in the step
text, is read here from explorer_data_v16f.json (melanoma Krijgsveld, keratinocyte J747P3 DESeq2) or the GSE268564 fibroblast
calls; none is typed by hand. T cells and macrophages have no +/-UV data. Every step link is asserted to exist in the explorer
data. Changes vs v1: N2-N6 filled; uv() handles T_cell/macrophage columns and NaN fibroblast padj. Writes narratives_v2.json
(v1 file kept)."""
import json, math, pandas as pd
exec(open('build_narratives_v1.py').read().split("OTHER = [")[0])   # reuse v1 data loading, SRC, uv(), nodes(), N1
SRC['none'] = 'No ±UV data for this cell type in our files'
_uv1 = uv
def uv(g, cell):
    if cell in ('T_cell', 'macrophage'):
        return dict(log2fc=None, padj=None, sig=False, src=SRC['none'], cell_label=cell.replace('_', ' '))
    r = _uv1(g, cell)
    if r['padj'] is not None and isinstance(r['padj'], float) and math.isnan(r['padj']): r['padj'] = None; r['sig'] = False
    return r
def nodes(spec): return [dict(gene=g, col=c, uv=uv(g, c)) for g, c in spec]
def V(g, cell):  # number for the step text, from the data
    v = uv(g, cell)['log2fc']; assert v is not None, (g, cell); return f'{v:+.2f}'
def C(cid, label): return dict(id=cid, label=label, cell=cid)
MEL, KC, FBc, TC, MAC = C('melanoma', 'Melanoma cell'), C('keratinocyte', 'Keratinocyte'), C('fibroblast', 'Fibroblast'), C('T_cell', 'T cell'), C('macrophage', 'Macrophage')
SRCLINE = 'Narrative {} of the Doc of 26 Nov. Links: table v16b / explorer data v16f; quote classes: rulebook 3.1c.'
kc_il1b = N['IL1B']['kc_uv']['log2fc']

N2 = dict(id='N2', short='IL-1 / IL-18', title='Melanoma cells make more IL-1β and IL-18; UVB keratinocytes switch to the decoy receptor',
  columns=[MEL, KC, TC, MAC],
  nodes=nodes([('IL1B', 'melanoma'), ('IL18', 'melanoma'), ('IL1R1', 'keratinocyte'), ('IL1RAP', 'keratinocyte'), ('IL1R2', 'keratinocyte'),
               ('IL18R1', 'T_cell'), ('IL18RAP', 'T_cell'), ('IL18BP', 'macrophage')]),
  steps=[
    dict(title='1. UV raises IL-1β and IL-18 in melanoma cells',
         text=f"In the whole-cell lysate, IL-1β ({V('IL1B','melanoma')}) and IL-18 ({V('IL18','melanoma')}) rise after UV. This is cell content: secretion was not measured.",
         values=['IL1B', 'IL18'], links=[]),
    dict(title='2. UVB keratinocytes lower the signalling receptor pair',
         text=f"IL-1β signals through IL1R1 with IL1RAP (crystal structures). UVB keratinocytes lower both: IL1R1 {V('IL1R1','keratinocyte')}, IL1RAP {V('IL1RAP','keratinocyte')}.",
         values=['IL1R1', 'IL1RAP'], links=['IL1B|IL1R1', 'IL1B|IL1RAP']),
    dict(title='3. ...and raise the decoy receptor IL1R2',
         text=f"IL1R2 binds IL-1β but does not signal (UniProt: non-signalling receptor for IL1A, IL1B and IL1RN; structure). UVB keratinocytes raise it ({V('IL1R2','keratinocyte')}), so they may soak up melanoma IL-1β rather than respond to it.",
         values=['IL1R2'], links=['IL1B|IL1R2']),
    dict(title='4. IL-18 reaches T cells and macrophages',
         text='IL-18 binds IL18R1 with IL18RAP on T cells (structure), and macrophages make IL-18 binding protein, which binds IL-18 and blocks it (UniProt; structure). We have no ±UV data for T cells or macrophages.',
         values=['IL18R1', 'IL18RAP', 'IL18BP'], links=['IL18|IL18R1', 'IL18|IL18RAP', 'IL18|IL18BP'])],
  untested=f'Whether melanoma cells release IL-1β and IL-18 (we only have lysate levels). UVB keratinocytes also raise IL1B themselves ({kc_il1b:+.2f}), so melanoma IL-1β is not the only source.',
  test='IL-1β and IL-18 ELISA on melanoma-conditioned medium ±UV, then an IL1R1 reporter or IL-8 readout in keratinocytes.',
  source=SRCLINE.format('N2'))

N3 = dict(id='N3', short='Basement membrane', title='Melanoma cells take a larger share of the basement-membrane supply while neighbours loosen their grip',
  columns=[MEL, KC, FBc],
  nodes=nodes([('LAMA5', 'melanoma'), ('NID1', 'melanoma'), ('COL4A1', 'melanoma'), ('TNC', 'melanoma'), ('FN1', 'melanoma'),
               ('ITGA6', 'keratinocyte'), ('BCAM', 'keratinocyte'), ('ITGA3', 'keratinocyte'), ('ADGRG6', 'keratinocyte'), ('ITGB6', 'keratinocyte'), ('ITGA5', 'keratinocyte'),
               ('LAMB1', 'fibroblast'), ('COL4A2', 'fibroblast'), ('COL1A1', 'fibroblast')]),
  steps=[
    dict(title='1. UV raises basement-membrane and matrix proteins in melanoma cells',
         text=f"Laminin α5 ({V('LAMA5','melanoma')}), nidogen-1 ({V('NID1','melanoma')}) and fibronectin ({V('FN1','melanoma')}) rise in the lysate; collagen IV α1 ({V('COL4A1','melanoma')}) and tenascin-C ({V('TNC','melanoma')}) rise on the surface.",
         values=['LAMA5', 'NID1', 'COL4A1', 'TNC', 'FN1'], links=[]),
    dict(title='2. UVB keratinocytes lower their laminin receptors',
         text=f"Laminin-511 binds integrin α6β1 (structure) and BCAM (structure); nidogen-1 binds α3β1 (paper). UVB keratinocytes lower ITGA6 ({V('ITGA6','keratinocyte')}), BCAM ({V('BCAM','keratinocyte')}) and ITGA3 ({V('ITGA3','keratinocyte')}).",
         values=['ITGA6', 'BCAM', 'ITGA3'], links=['LAMA5|ITGA6', 'LAMA5|BCAM', 'NID1|ITGA3']),
    dict(title='3. ...and their collagen IV and tenascin-C receptors',
         text=f"Collagen IV binds ADGRG6 (GPR126) and tenascin-C binds αvβ6 (papers). UVB keratinocytes lower ADGRG6 ({V('ADGRG6','keratinocyte')}) and ITGB6 ({V('ITGB6','keratinocyte')}).",
         values=['ADGRG6', 'ITGB6'], links=['COL4A1|ADGRG6', 'TNC|ITGB6']),
    dict(title='4. One exception: the fibronectin receptor goes up',
         text=f"Fibronectin binds α5β1 (structure), and UVB keratinocytes raise ITGA5 a little ({V('ITGA5','keratinocyte')}).",
         values=['ITGA5'], links=['FN1|ITGA5']),
    dict(title='5. UVB fibroblasts make less of their own basement membrane',
         text=f"In chronic-UVB fibroblasts LAMB1 ({V('LAMB1','fibroblast')}), COL4A2 ({V('COL4A2','fibroblast')}) and COL1A1 ({V('COL1A1','fibroblast')}) fall (RNA, GSE268564 only). The IPA pathway 'Laminin interactions' points the same way (up in the melanoma lysate, down in NHEK).",
         values=['LAMB1', 'COL4A2', 'COL1A1'], links=[])],
  untested='Whether melanoma cells deposit this matrix: lysate and surface levels are not deposition. Serum vitronectin may confound matrix readouts.',
  test='Laminin and collagen IV immunostaining of melanoma–keratinocyte co-culture ±UV, or keratinocyte adhesion on matrix laid down by melanoma cells.',
  source=SRCLINE.format('N3'))

N4 = dict(id='N4', short='EGFR ligands', title='UVB keratinocytes raise EGFR ligands while melanoma surface EGFR falls',
  columns=[MEL, KC, FBc],
  nodes=nodes([('EGFR', 'melanoma'), ('TNC', 'melanoma'), ('TGFA', 'keratinocyte'), ('EREG', 'keratinocyte'), ('HBEGF', 'keratinocyte'), ('EPGN', 'keratinocyte'), ('DCN', 'fibroblast')]),
  steps=[
    dict(title='1. UV lowers EGFR on the melanoma surface',
         text=f"Surface EGFR falls after UV ({V('EGFR','melanoma')}).",
         values=['EGFR'], links=[]),
    dict(title='2. UVB keratinocytes raise three EGFR ligands',
         text=f"TGF-α (structure), epiregulin (structure) and HB-EGF (paper) bind EGFR. UVB keratinocytes raise TGFA ({V('TGFA','keratinocyte')}), EREG ({V('EREG','keratinocyte')}) and HBEGF ({V('HBEGF','keratinocyte')}), and lower epigen ({V('EPGN','keratinocyte')}).",
         values=['TGFA', 'EREG', 'HBEGF', 'EPGN'], links=['EGFR|TGFA', 'EGFR|EREG', 'EGFR|HBEGF', 'EGFR|EPGN']),
    dict(title='3. Other EGFR binders rise too',
         text=f"Tenascin-C rises on the melanoma surface ({V('TNC','melanoma')}) and decorin rises in UVB fibroblasts ({V('DCN','fibroblast')}); both are shown to bind EGFR (papers).",
         values=['TNC', 'DCN'], links=['EGFR|TNC', 'EGFR|DCN'])],
  untested='Whether these ligands cause the loss of surface EGFR (meeting point C1b is still open): nothing in our files shows ligand-driven EGFR loss.',
  test='pEGFR and pERK in melanoma cells given UVB-keratinocyte-conditioned medium, with and without an HB-EGF block.',
  source=SRCLINE.format('N4'))

N5 = dict(id='N5', short='Leukocyte grip and complement shield', title='Melanoma cells become easier for leukocytes to grip but shield themselves from complement',
  columns=[MEL, TC, MAC],
  nodes=nodes([('ICAM1', 'melanoma'), ('ICAM5', 'melanoma'), ('CADM1', 'melanoma'), ('LTBR', 'melanoma'), ('FAS', 'melanoma'), ('PVR', 'melanoma'),
               ('C3', 'melanoma'), ('CD55', 'melanoma'), ('CD59', 'melanoma'),
               ('ITGAL', 'T_cell'), ('ITGB2', 'T_cell'), ('CRTAM', 'T_cell'), ('LTB', 'T_cell'), ('FASLG', 'T_cell'), ('TIGIT', 'T_cell'), ('CD226', 'T_cell'),
               ('ITGAM', 'macrophage'), ('ADGRE5', 'macrophage')]),
  steps=[
    dict(title='1. UV raises the LFA-1 ligands ICAM-1 and ICAM-5',
         text=f"ICAM-1 ({V('ICAM1','melanoma')}) and ICAM-5 ({V('ICAM5','melanoma')}) rise on the melanoma surface; both bind LFA-1 (αLβ2) on leukocytes (structures).",
         values=['ICAM1', 'ICAM5'], links=['ICAM1|ITGAL', 'ICAM1|ITGB2', 'ICAM5|ITGAL', 'ICAM5|ITGB2']),
    dict(title='2. More T-cell contact molecules rise',
         text=f"CADM1 ({V('CADM1','melanoma')}, binds CRTAM), LTβR ({V('LTBR','melanoma')}, binds LTβ), FAS ({V('FAS','melanoma')}, binds FAS ligand) and PVR ({V('PVR','melanoma')}, lysate; binds TIGIT and CD226) rise. We have no ±UV data for T cells.",
         values=['CADM1', 'LTBR', 'FAS', 'PVR'], links=['CADM1|CRTAM', 'LTBR|LTB', 'FAS|FASLG', 'PVR|TIGIT', 'PVR|CD226']),
    dict(title='3. ...but the complement shield rises as well',
         text=f"C3 rises on the surface ({V('C3','melanoma')}) and binds the macrophage receptor CR3 (ITGAM; structure). At the same time CD55 ({V('CD55','melanoma')}, binds CD97/ADGRE5) and CD59 ({V('CD59','melanoma')}) rise; UniProt describes CD59 as a potent inhibitor of the complement membrane attack complex. CD59 has no complement partner in this network.",
         values=['C3', 'CD55', 'CD59'], links=['C3|ITGAM', 'CD55|ADGRE5'])],
  untested='Whether the net effect is more or less immune contact. There are no ±UV data on the T cells or macrophages, so we cannot say whether their receptors change.',
  test='T-cell activation (CD69, CD25) in melanoma co-culture ±UV, with and without an ICAM-1 block.',
  source=SRCLINE.format('N5'))

N6 = dict(id='N6', short='Contact cues', title='Contact cues between melanoma cells and keratinocytes fall out of step',
  columns=[MEL, KC],
  nodes=nodes([('EPHA3', 'melanoma'), ('PLXNB2', 'melanoma'), ('PLXNB3', 'melanoma'), ('DSG2', 'melanoma'),
               ('EFNA5', 'keratinocyte'), ('EFNA3', 'keratinocyte'), ('SEMA4A', 'keratinocyte'), ('DSC1', 'keratinocyte')]),
  steps=[
    dict(title='1. Eph receptor up, ephrins down',
         text=f"EPHA3 rises on the melanoma surface ({V('EPHA3','melanoma')}); its ligands ephrin-A5 (structure) and ephrin-A3 (paper) fall in UVB keratinocytes ({V('EFNA5','keratinocyte')}, {V('EFNA3','keratinocyte')}).",
         values=['EPHA3', 'EFNA5', 'EFNA3'], links=['EPHA3|EFNA5', 'EPHA3|EFNA3']),
    dict(title='2. Plexins up, semaphorin down',
         text=f"Plexin-B2 ({V('PLXNB2','melanoma')}) and plexin-B3 ({V('PLXNB3','melanoma')}) rise on the melanoma surface; their ligand SEMA4A falls in UVB keratinocytes ({V('SEMA4A','keratinocyte')}).",
         values=['PLXNB2', 'PLXNB3', 'SEMA4A'], links=['PLXNB2|SEMA4A', 'PLXNB3|SEMA4A']),
    dict(title='3. Desmosome partners move apart',
         text=f"Desmoglein-2 rises in the melanoma lysate ({V('DSG2','melanoma')}); its partner desmocollin-1 falls sharply in UVB keratinocytes ({V('DSC1','keratinocyte')}).",
         values=['DSG2', 'DSC1'], links=['DSG2|DSC1'])],
  untested='Whether contact between the cells actually changes. The DSC1 drop may reflect keratinocyte differentiation state rather than UV crosstalk. Lowest priority of the six.',
  test='Lowest priority. If pursued: melanoma–keratinocyte contact and spreading in co-culture ±UV, with and without an EphA3 block.',
  source=SRCLINE.format('N6'))

NARS = [N1, N2, N3, N4, N5, N6]
for nar in NARS:
    genes = {n['gene'] for n in nar['nodes']}; cols = {c['id'] for c in nar['columns']}
    assert len(genes) == len(nar['nodes']), nar['id']
    for n in nar['nodes']: assert n['gene'] in N and n['col'] in cols, (nar['id'], n['gene'])
    for st in nar['steps']:
        for g in st['values']: assert g in genes, (nar['id'], g)
        for l in st['links']:
            a, b = l.split('|'); assert a in genes and b in genes, l
            assert any({e['source'], e['target']} == {a, b} for e in d['edges']), l
out = dict(version='narratives v2 (26 Nov 2026)', banner='Hypothesis built from sourced links and co-occurring UV changes. Not a tested result and not a time course.',
           narratives=NARS)
json.dump(out, open('narratives_v2.json', 'w'), indent=1, ensure_ascii=False)
for nar in NARS[1:]:
    print(nar['id'], nar['title'])
    for st in nar['steps']: print('  ', st['text'])
