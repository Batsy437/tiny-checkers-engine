import json,os,sys,urllib.request as r
U=os.environ.get('MAKEFUN_ENV_URL')or sys.exit('no env')
A=[]
for i in range(32):
 q=i//4;f=i%4*2+q%2;A.append([])
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=q+d,f+e;X,Y=q+2*d,f+2*e
  A[i].append((x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1,X*4+(Y-X%2)//2 if 0<=X<8 and 0<=Y<8 else -1,d))
V=[[0]*32 for _ in range(5)]
for i in range(32):
 q=i//4;f=i%4*2+q%2;m=q*7+(6 if f in(3,4)else 3 if f in(2,5)else 0);k=int(3*(6-(abs(q-3.5)+abs(f-3.5))))
 V[1][i]=100+m;V[2][i]=300+k;V[3][31-i]=-100-m;V[4][31-i]=-300-k
T={};K=[None]*64;H=[0]*2048;N=0;D=16000;M=100000
class Z(Exception):pass
def C(b,s,p,P,T2,o):
 j=0
 for a,l,d in A[s]:
  if a<0 or l<0:continue
  q=b[a]
  if q==0 or(q<3)==(p<3)or b[l]or(p==1 and d<0)or(p==3 and d>0):continue
  j=1;b[s]=0;b[a]=0;b[l]=p;P.append(l);T2.append(a);w=l//4
  if(p==1 and w==7)or(p==3 and w==0):o.append((tuple(P),tuple(T2)))
  else:C(b,l,p,P,T2,o)
  P.pop();T2.pop();b[s]=p;b[a]=q;b[l]=0
 if not j and len(P)>1:o.append((tuple(P),tuple(T2)))
def G(b,w):
 o=[];m=[];n=((1,2),(3,4))[w]
 for s in range(32):
  p=b[s]
  if p in n:m.append(s);C(b,s,p,[s],[],o)
 if o:return o
 for s in m:
  p=b[s]
  for a,l,d in A[s]:
   if a<0 or b[a]or(p==1 and d<0)or(p==3 and d>0):continue
   o.append(((s,a),()))
 return o
def Y(b,m,c):
 P,T2=m;n=b[:];p=n[P[0]];n[P[0]]=0;c-=V[p][P[0]]
 for t in T2:c-=V[n[t]][t];n[t]=0
 w=P[-1]//4
 if p==1 and w==7:p=2
 elif p==3 and w==0:p=4
 n[P[-1]]=p;return n,c+V[p][P[-1]]
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=V[p][i]
 return s
def S(b,w,d,a,B,y,c):
 global N;N+=1
 if N>D:raise Z
 k=(bytes(b),w);e=T.get(k);t=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:B=min(B,e[1])
  if a>=B:return e[1]
  t=e[3]
 m=G(b,w)
 if not m:return -M+y
 if d<=0:
  if not m[0][1]:return c if w==0 else -c
  m.sort(key=lambda z:-len(z[1]))
  for z in m:
   n,u=Y(b,z,c);v=-S(n,1-w,d-1,-B,-a,y+1,u)
   if v>a:a=v
   if a>=B:return a
  return a
 a0=a
 m.sort(key=lambda z:(z!=t,z!=K[y]if y<64 else 1,-len(z[1]),not((b[z[0][0]]==1 and z[0][-1]//4==7)or(b[z[0][0]]==3 and z[0][-1]//4==0)),-H[(w<<10)|(z[0][0]<<5)|z[0][-1]]))
 f=-10**9;g=m[0]
 for i,z in enumerate(m):
  n,u=Y(b,z,c)
  if i:v=-S(n,1-w,d-1,-a-1,-a,y+1,u)
  else:v=-S(n,1-w,d-1,-B,-a,y+1,u)
  if i and a<v<B:v=-S(n,1-w,d-1,-B,-a,y+1,u)
  if v>f:f=v;g=z
  if f>a:a=f
  if a>=B:
   if not z[1]and y<64:K[y]=z;H[(w<<10)|(z[0][0]<<5)|z[0][-1]]+=d*d
   break
 if len(T)>300000:T.clear()
 if abs(f)<M-100:
  h=0
  if f<=a0:h=2
  elif f>=B:h=1
  T[k]=(d,f,h,g)
 return f
def R(b,w,c):
 global N,D
 m=G(b,w)
 if len(m)==1:return m[0]
 n=sum(p>0 for p in b);D=6000 if n<=6 else 10000 if n<=10 else 16000
 f=m[0];N=0
 for d in range(1,13):
  try:
   m.sort(key=lambda z:z!=f);a=-10**9;g=f
   for i,z in enumerate(m):
    n2,u=Y(b,z,c)
    if i:v=-S(n2,1-w,d-1,-a-1,-a,1,u)
    else:v=-S(n2,1-w,d-1,-10**9,-a,1,u)
    if i and a<v:v=-S(n2,1-w,d-1,-10**9,-a,1,u)
    if v>a:a=v;g=z
   f=g
  except Z:break
 return f
def P(p,y):
 q=r.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with r.urlopen(q,timeout=30)as s:return json.load(s)
 except Exception as e:sys.exit(str(e))
def Q(s):
 t=s.split();return[{'.':0,'b':1,'B':2,'w':3,'W':4}[c]for c in t[0]],0 if t[1]=='b' else 1
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,w=Q(g['position']);L=g['legal_moves']
  if len(L)==1:v=L[0]
  else:
   v=''.join('abcdefgh'[((x%4)*2+x//4%2)]+str(x//4+1)for x in R(b,w,E(b))[0])
   if v not in L:v=L[0]
  g=P('/move',{'game':g['game'],'move':v})
