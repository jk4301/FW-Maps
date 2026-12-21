import re
ORD={'first':'1st','second':'2nd','third':'3rd','fourth':'4th','fifth':'5th','sixth':'6th','seventh':'7th','eighth':'8th','ninth':'9th','tenth':'10th'}
W={'north':'n','south':'s','east':'e','west':'w','northeast':'ne','northwest':'nw','southeast':'se','southwest':'sw','street':'st','avenue':'ave','boulevard':'blvd','road':'rd','drive':'dr','lane':'ln','trail':'trl','parkway':'pkwy','highway':'hwy','place':'pl','court':'ct','circle':'cir','terrace':'ter','freeway':'fwy'}
def norm(s):
    s=s.lower().replace('’','').replace("'",'').replace('.','').replace(',','').replace('-',' ').replace('/',' ')
    s=re.sub(r'\bmc ','mc',s)
    return ' '.join(ORD.get(w,W.get(w,w)) for w in s.split())
