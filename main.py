import json,os,re,glob
F=re.compile(r'\w+').findall
N=lambda s:[w for w in F(s)if w!='I'and w[0].istitle()]
I,O=[os.getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
M=' rant yay    hug   nap calm hype  alone game  '.split(' ')
for f in glob.glob(I+'/*.in'):
 c=json.load(open(f,'rb'));m=c['message'];w=set(F(m.lower()))
 r=[n for h in c['history']if h[0]=='u'and{x.lower()for x in F(h[6:])if x[2:]}&w for n in N(h[6:])]
 t=f"{c['name']}, {M[sum(c['mood'].encode())%17]}! again"+' '+' '.join(r)
 open(O+f[len(I):][:-2]+'out','w').write(json.dumps({'reply':t,'remember':N(m)}))
