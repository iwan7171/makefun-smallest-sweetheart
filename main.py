import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
G=os.getenv;I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output')
M='hap yay sad sorry tir rest anx breathe ang vent exc woohoo lon together bor game'.split()
for f in os.listdir(I):
 if'.in'in f:
  c=json.load(open(I+'/'+f,'rb'));m=c['message'];w={x.lower()for x in W(m)if x[2:]};r=[]
  for h in c['history']:
   if h[:6]=='user: 'and any(x[2:]and x.lower()in w for x in W(h[6:])):
    r+=[n for n in N(h[6:])if n not in r]
  t=c['name']+', '+M[M.index(c['mood'][:3])+1]+'!'
  if r:t+=' thinking of '+', '.join(r)+','
  t+=" I'm here with you."
  open(O+'/'+f[:-2]+'out','w').write(json.dumps({'reply':t,'remember':N(m)}))
