import os;f,=os.listdir('/input');a=open('/input/'+f).read().split()[1:];p=open('/output/'+f[:-2]+'out','w')
while a:
 r=int(a[0]);a=a[2:];w=len(a[0])+1;g='#'.join(a[:r])+'#'*w;a=a[r:];v={g.find('S'):0};q=[*v]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]!='#'and y not in v:v[y]=v[x]+1;q+=y,
 print(v.get(g.find('E'),-1),file=p)