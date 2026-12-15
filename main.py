import os as z
n,=z.listdir('/input')
t=open('/input/'+n).read().split()[1:]
o=open('/output/'+n[:-2]+'out','w')
while t:
 h,c=map(int,t[:2]);c+=1;t=t[2:]
 m='#'.join(t[:h])+'#'*c;t=t[h:]
 s={m.find('S'):0};b=[*s]
 for u in b:
  for k in 1,-1,c,-c:
   if m[j:=u+k]!='#'and j not in s:s[j]=s[u]+1;b+=j,
 print(s.get(m.find('E'),-1),file=o)
