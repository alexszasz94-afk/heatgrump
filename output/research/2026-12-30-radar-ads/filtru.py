import json,re,datetime,collections,pathlib
ROOT=pathlib.Path('/home/user/heatgrump/output/research/2026-12-30-radar-ads')
G=json.load(open('g2.json'))
K='''1:1,3,8,11,14,16,18
2:0
3:12,19
4:3,5-7,10,12-14,16,18,21,24,25
5:0-16,18,21-24
6:0
7:0,1,3
11:0-6,8,10,12,13
13:1,3-5
14:0-14,16
15:2,6,7,13,16-25,27-29
18:0,1,5
21:1,3-10,12-14,16,18-22,24,26,27
22:0-26,29
23:0-6,9,10,12,14,25,27,28
24:0
25:0
26:0-13,16,17,20
27:1,3,4
28:0,1
29:2,5,13,21,22
30:0,1,3,5,7,8,14,15,17-22
31:0,3
32:0,4
33:1,3-9
34:1,4,7,9-11,15-18
35:1-6,8-10,12-21,23-26,28-32
36:0-7,10,11,14,16-19,21,22,24,25
37:0-4,9-17,19-23,25,26
38:1,3-5,7,9,14,17,18
39:0,1,5,6,8,9,15,27
40:0-24
41:2-5,8,10,11
42:1-11,13-16,18-23,25,27
43:0-6,10-17,20
44:11,13,14
46:0,3
47:18
49:0-7,9-12,16
50:0-5,8-16,18,21,22
51:0,2,4,8-10,12,14,15,17,19
52:0-6
53:0-7,9-11,14-16,18,20,21
54:1
55:0,3-7,9
56:0,2-4,6-8
57:2-8,10
58:2-5,8,14-16,18,20,21,24,26,27
59:0-2,5,16
61:4,15,16,20,21
63:0-3,7-22
64:3,5-11,14-18,21-24,26,29
65:14
66:0-3,5,8,11,12,14,15
67:7
69:1,4,14,15
70:0-4,6-8,10-15,17-22
71:2,5,8,11-13,15
72:4,7-9,17
73:1-3,15,19-21,24,25
74:0-2
75:0,4,5,7-21
76:0-9,11-14
78:1-3,6,14,16-18,24,29
79:0,4,9
80:9,10,12,14,16,17,22,25,29
81:0,1,3-7,10,15,16,18-20,22-24,28,29
82:0,1,3,6,7,10,11,13
83:0-13
84:3-6,8-12,14,15,18
85:0,2,3,8,9,14-16,18-22,24,26,27,29
87:0,1,3,4,6,8,10,14
88:0,1,3-6,8-12,14,16-24,26,28-30
90:1-12
91:13-17,21,22,24
92:0,2-10,15,18,22,25,28,30
94:0-4,7
95:0-8,10,11,14,15,19-21,25
96:0-17
98:0-3,5-17
99:0-27
100:0-5
101:0,4,5
102:11,13-16,24
103:3
104:0,1
106:1-9,13,14,17,18,20,22,23,25-27
107:1,2
108:1,4-8,11-14,17-19
109:10,19
110:0,1,3,6,7,9-13,17-19,22,24,26-28,30-32
111:0-7,9,11,12
112:1,3,6,7,10,11,14,15,19,22,23
114:0
115:0-6,11'''
# același vânzător pe mai multe domenii
SAME={'needfull.in':'needfull.in / nescart.in','nescart.in':'needfull.in / nescart.in','step2buy.com':'naaptol.co.in','sorandi.com':'vanitymirrorpro.com','petprinted.co.uk':'pet-printed.com','barvelle.net':'barvelle.net','patiyu.com':'patiyu.com','purepathshop.ca':'purepathshop.co','norbbshop.com':'blessrich.com / norbbshop.com','blessrich.com':'blessrich.com / norbbshop.com','meylora':'','thecatvetreport.com':'trypurestream.com'}
GEN=('fb.me','fb.com','facebook.com','instagram.com','api.whatsapp.com','play.google.com','amazon.','amzn','amzlink','link.amazon','a.co','bit.ly','shopee','s.shopee','walmart.com','chewy.com','temu.com','urlgeni','itsblossom','langehair','doubleclick','elisium','globalvisitlog')
def shop(a):
    d=a['link'].split('//')[-1].split('/')[0].lower();d=re.sub(r'^(www|m|uk|ca|au|us|eu|shop|get|try|order|buy|offer|offers|sale|cc|gh|om|trk|funnel|t)\.(?=[^.]+\.)','',d)
    if 'hammock-cat-bed' in a['link']: return 'bestnfast / belineli (rețea, 12 țări)'
    if not d or any(d.startswith(g) or ('.'+g) in d or g in d for g in GEN): return a['page'].strip()
    return SAME.get(d,d)
P={p['id']:p for p in json.loads((ROOT/'produse.json').read_text())}
today=datetime.date(2027,1,1);rows=[];tot=kept=0
(ROOT/'auto').mkdir(exist_ok=True)
for f in (ROOT/'auto').glob('*.json'): f.unlink()
def ex(s):
    o=set()
    for x in s.split(','):
        a,_,b=x.partition('-');o|=set(range(int(a),int(b or a)+1))
    return o
KK={f"r{int(l.split(':')[0]):03d}":ex(l.split(':')[1]) for l in K.splitlines()}
for i,p in P.items():
    ads=json.loads((ROOT/'brut'/f'{i}.json').read_text())['ads'];tot+=len(ads)
    bad=[k for k in KK.get(i,()) if k>=len(G[i])]
    if bad: print("!!",i,bad,len(G[i]));KK[i]-=set(bad)
    ids={x for k in KK.get(i,()) for x in G[i][k]}
    o=[{'id':a['id'],'page':shop(a),'start':a['start'],'n':a['n']} for a in ads if a['id'] in ids]
    kept+=len(o)
    if not o: rows.append((0,i,p['n'],0,0,0,0,''));continue
    (ROOT/'auto'/f'{i}.json').write_text(json.dumps({'ads':o},ensure_ascii=False))
    old=max((today-datetime.date.fromisoformat(a['start'])).days for a in o if a['start']);c=collections.Counter(a['page'] for a in o);va=max(a['n'] for a in o)
    rows.append((len(o),i,p['n'],len(c),old,va,sum((today-datetime.date.fromisoformat(a['start'])).days>=30 for a in o),', '.join(f'{k}×{v}' for k,v in c.most_common(4))))
print(tot,kept,len(KK))
def sc(r): return (40 if r[4]>=60 else 30 if r[4]>=30 else 15 if r[4]>=14 else 5)+(25 if r[3]>=3 else 12 if r[3]==2 else 0)+(25 if r[5]>=10 else 12 if r[5]>=4 else 0)+(10 if r[0]>=5 else 0)
for r in sorted(rows,key=lambda r:(-sc(r),-r[6])):
    if r[0]: print(r[1],r[2],'|s',sc(r),'recl',r[0],'mag',r[3],'vechi',r[4],'var',r[5],'≥30z',r[6],'|',r[7])
print('FARA:',', '.join(r[1]+' '+r[2] for r in rows if not r[0]))
