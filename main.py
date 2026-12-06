import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'visit','bored':'game'}
W=re.compile(r'\w+').findall
N=lambda t:[w for w in W(t)if w[0].isupper()]
E=os.getenv
I=E('MAKEFUN_INPUT_DIR')or'/input'
O=E('MAKEFUN_OUTPUT_DIR')or'/output'
i=os.listdir(I)[0]
d=json.load(open(I+'/'+i,'rb'))
n,o,h,g=d.values()
m={w.lower()for w in W(g)if w[2:]}
c=[]
for x in h:
 if x[0]=='u'and m&{*map(str.lower,W(x[6:]))}:c+=N(x[6:])
r=n+','+M[o]+'!'+' '.join(c)+' again.'
os.makedirs(O,exist_ok=1)
json.dump(dict(reply=r,remember=N(g)),open(f'{O}/{i[:-3]}.out','w'))
