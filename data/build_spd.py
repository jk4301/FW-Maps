import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from norm import norm
def nm(p,n,t,sx=''): return ' '.join(x for x in (p,n,t,sx) if x)
d=json.load(open('../big/artD.json'))
names={norm(nm(*k)) for k in d['keys']}
ALIAS={'Bailey Boswell Road':['E BAILEY BOSWELL RD','W BAILEY BOSWELL RD'],'Caylor Road':['N CAYLOR RD','W CAYLOR RD'],'Clifford Avenue':['CLIFFORD ST'],
 'Fuller Avenue':['W FULLER AVE'],'Garden Acres Road':['GARDEN ACRES DR'],'Hicks Field Road East':['E HICKS FIELD RD'],'John T. White Boulevard':['JOHN T WHITE RD'],
 'Paint Pony Trail':['PAINT PONY TRL N'],'Raider Road':['RAIDER DR'],'Silver Creek Road North':['SILVER CREEK RD'],'Texan Road':['TEXAN DR'],'Wichita Avenue':['WICHITA ST'],
 'Baird Road':['BAIRD DR'],'Bilglade':['BILGLADE RD'],'Cantey Street':['W CANTEY ST','E CANTEY ST'],'Chaplin Road':['CHAPLIN DR'],'East Elmwood Avenue':['ELMWOOD AVE'],
 'El Campo Boulevard':['EL CAMPO AVE'],'Hampshire Boulevard South':['S HAMPSHIRE BLVD'],'Hughes Avenue':['N HUGHES AVE','S HUGHES AVE'],'Jessamine Street':['W JESSAMINE ST'],
 'Morley Drive':['MORLEY AVE'],'Morningside Drive':['E MORNINGSIDE DR'],'Nashville Street':['NASHVILLE AVE'],'Overton Park East':['OVERTON PARK DR E'],'Overton Park West':['OVERTON PARK DR W'],
 'Spurgeon Street':['W SPURGEON ST'],'Staghorn Circle':['STAGHORN CIR N','STAGHORN CIR S'],'Twin Creek Drive':['TWIN CREEKS DR'],
 'Alameda Street':['ALEMEDA ST']}
def rng(b):
    if b=='ALL': return [0,99999]
    p=[int(x) for x in b.split('-')];return [min(p),max(p)] if len(p)>1 else [p[0],p[0]]
out={'st':{},'sz':{}};unm={'st':set(),'sz':set()}
for f,k in (('streets.tsv','st'),('school.tsv','sz')):
    for l in open(f):
        n,b,m=l.rstrip('\n').split('\t')
        if 'Frontage Road' in n: continue
        keys=[x for x in ([norm(a) for a in ALIAS.get(n,[])] or [norm(n)]) if x in names]
        if not keys: unm[k].add(n);continue
        for x in keys: out[k].setdefault(x,[]).append(rng(b)+[int(m)])
out['af']={norm('JACKSBORO HWY'):[[7500,12300,40]]}
out['hw']=json.load(open('hwy.json'))
json.dump(out,open('spd.json','w'),separators=(',',':'))
print('unmatched streets',sorted(unm['st']));print('unmatched school',sorted(unm['sz']))
