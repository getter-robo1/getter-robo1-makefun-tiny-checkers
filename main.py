import os,json,urllib.request as u
R=[(i//4,(i%4)*2+(i//4)%2) for i in range(32)]
NM=[chr(97+f)+str(r+1) for r,f in R]
def S(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
JM=[[(S(r+2*a,f+2*b),S(r+a,f+b)) for a,b in D] for r,f in R]
JB=[J[:2] for J in JM];JW=[J[2:] for J in JM]
PS=[4*r+(4 if 2<=f<=5 else -1) for r,f in R]
PK=[(3 if 2<=f<=5 else 0)+(2 if 3<=r<=4 else 0) for r,f in R]
K=160
def jm(b,i,s,p,c):
 q=b[i];o=[]
 ds=(0,1,2,3) if abs(q)==2 else (0,1) if s>0 else (2,3)
 for d in ds:
  l,m=JM[i][d]
  if l<0 or b[l] or b[m]*s>=0:continue
  v=b[m];b[m]=0;b[i]=0;b[l]=q
  if abs(q)==1 and (l//4==7 and s>0 or l//4==0 and s<0):
   b[l]=2*s;o.append((p+(l,),c+(m,)))
  else:
   r=jm(b,l,s,p+(l,),c+(m,));o+=r if r else [(p+(l,),c+(m,))]
  b[l]=0;b[i]=q;b[m]=v
 return o
def gn(b,s):
 c=[];m=[]
 for i,q in enumerate(b):
  if q*s>0:
   J=JM[i] if abs(q)==2 else JB[i] if s>0 else JW[i]
   for l,md in J:
    if l>=0 and not b[l] and b[md]*s<0:c+=jm(b,i,s,(i,),());break
    if md>=0 and not b[md]:m.append(((i,md),()))
 return c or m
def ev(b,s):
 t=0
 for i,q in enumerate(b):
  if q==s:t+=100+PS[i]
  elif q==2*s:t+=K+PK[i]
  elif q==-s:t-=100+PS[31-i]
  elif q==-2*s:t-=K+PK[31-i]
 return t
def ap(b,m):
 n=b[:];q=n[m[0][0]];n[m[0][0]]=0
 for c in m[1]:n[c]=0
 e=m[0][-1]
 n[e]=(2 if q>0 else -2) if abs(q)==1 and (e//4==7 and q>0 or e//4==0 and q<0) else q
 return n
TT={};KL={};N=[0];CAP=[20000]
class A(Exception):pass
def qs(b,s,a,be,p,c):
 if c>=40:return 0
 N[0]+=1
 if N[0]>CAP[0]:raise A
 ms=gn(b,s)
 if not ms:return -10000+p
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 for m in ms:
  q=b[m[0][0]];e=m[0][-1]
  if not m[1] and not(abs(q)==1 and(e//4==7 and q>0 or e//4==0 and q<0)):continue
  v=-qs(ap(b,m),-s,-be,-a,p+1,0 if m[1] else c+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,p,c):
 if c>=40:return 0
 N[0]+=1
 if N[0]>CAP[0]:raise A
 if d<=0:return qs(b,s,a,be,p,c)
 k=(tuple(b),s,c);e=TT.get(k);ao=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 ms=gn(b,s)
 if not ms:return -10000+p
 ms.sort(key=lambda m:(0 if e and m==e[3] else 1 if m in KL.get(p,()) else 2,-len(m[1]),-PS[m[0][-1]]))
 bt=-99999;bm=None
 for j,m in enumerate(ms):
  w=0 if m[1] else c+1
  v=-sr(ap(b,m),-s,d-1,-a-1 if j else -be,-a,p+1,w)
  if j and a<v<be:v=-sr(ap(b,m),-s,d-1,-be,-a,p+1,w)
  if v>bt:bt=v;bm=m
  if bt>a:a=bt
  if a>=be:
   if not m[1]:KL[p]=[m]+KL.get(p,[])[:1]
   break
 TT[k]=(d,bt,2 if bt<=ao else 1 if bt>=be else 0,bm)
 return bt
def ch(b,s,lg,pl,c):
 CAP[0]=30000 if pl<150 else 8000
 if len(lg)==1:return lg[0]
 N[0]=0;TT.clear();bt=lg[0]
 for d in range(2,15):
  try:
   a=-99999;bb=bt
   ms=lg[:]
   if bt in ms:ms.remove(bt);ms.insert(0,bt)
   for m in ms:
    v=-sr(ap(b,m),-s,d-1,-99999,-a,1,0 if m[1] else c+1)
    if v>a:a=v;bb=m
   bt=bb
  except A:break
  if N[0]>CAP[0]:break
 return bt
U=os.environ['MAKEFUN_ENV_URL']
def post(x,o):
 q=u.Request(U+x,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q) as r:return json.load(r)
M={'b':1,'B':2,'w':-1,'W':-2,'.':0}
def idx(n):f=ord(n[0])-97;r=int(n[1])-1;return r*4+(f-(r&1))//2
def pmv(s):
 p=tuple(idx(s[i:i+2]) for i in range(0,len(s),2));return(p,tuple(S((R[a][0]+R[b][0])//2,(R[a][1]+R[b][1])//2) for a,b in zip(p,p[1:]) if abs(R[a][0]-R[b][0])==2))
def P(m):return post('/move',{'game':g['game'],'move':''.join(NM[i] for i in m[0])})
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  z=g['position'].split();b=[M[c] for c in z[0]];s=1 if z[1]=='b' else -1
  lg=[pmv(x) for x in g['legal_moves']]
  mv=ch(b,s,lg,g.get('plies',0),int(z[2]))
  try:g=P(mv)
  except Exception:
   lg.remove(mv)
   if not lg:break
   mv=lg[0];g=P(mv)
