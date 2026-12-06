import json,os,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+R[i]%2 for i in range(32)]
NB=[[-1]*4 for _ in range(32)]
JM=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(x,y) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  f=C[i]+x;r=R[i]+y
  if 0<=f<8 and 0<=r<8:
   NB[i][d]=r*4+(f-(r&1))//2
   f+=x;r+=y
   if 0<=f<8 and 0<=r<8:JM[i][d]=r*4+(f-(r&1))//2
MP=(4,2,2,4,2,3,3,2,3,5,5,3,5,7,7,5,7,9,9,7,9,11,11,9,12,14,14,12,16,16,16,16)
KP=(0,0,0,0,0,1,1,0,1,2,2,1,1,3,3,1,1,3,3,1,1,2,2,1,0,1,1,0,0,0,0,0)
LIM=20000
N=[0];TT={};KL={}
def sq(i):return F[C[i]]+str(R[i]+1)
def st(p):return"".join(map(sq,p))
def ps(s):
 b=[0]*32
 for i,c in enumerate(s[:32]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b
def px(n):
 f=F.index(n[0]);r=int(n[1])-1;return r*4+(f-(r&1))//2
def pm(m):return[px(m[i:i+2]) for i in range(0,len(m),2)]
def md(a,z):
 f=(C[a]+C[z])//2;r=(R[a]+R[z])//2;return r*4+(f-(r&1))//2
def jp(b,i,p):
 o=[]
 def rc(b,i,pa):
  f=False
  for d in range(4):
   if abs(p)==1 and (p>0)==(d>1):continue
   m=NB[i][d];l=JM[i][d]
   if m>=0 and l>=0 and b[m]*p<0 and b[l]==0:
    q=b[i];b[i]=0;t=b[m];b[m]=0;b[l]=q
    if abs(p)==1 and R[l]==(7 if p>0 else 0):o.append(pa+[l]);f=True
    elif rc(b,l,pa+[l]):f=True
    else:o.append(pa+[l]);f=True
    b[l]=0;b[m]=t;b[i]=q
  return f
 rc(b,i,[i]);return o
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jp(b,i,p)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if abs(p)==1 and (p>0)==(d>1):continue
    j=NB[i][d]
    if j>=0 and b[j]==0:m.append([i,j])
 return m
def ap(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z]-R[a])==2:c[md(a,z)]=0
 if abs(p)==1 and R[m[-1]]==(7 if p>0 else 0):p*=2
 c[m[-1]]=p;return c
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   v=(100,175)[abs(p)-1]+(MP,KP)[abs(p)-1][i if p>0 else i^31]
   t+=v if p>0 else -v
 if n<24:t+=t*(24-n)//32
 return t*s
def cv(b,m):
 return sum((100,175)[abs(b[md(a,z)])-1]for a,z in zip(m,m[1:])if abs(R[z]-R[a])==2)
def q(b,s,a,be,qd):
 N[0]+=1
 if N[0]>LIM:raise RuntimeError
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 if qd<=0:return a
 ms=gn(b,s)
 if not ms:return-10000
 if abs(R[ms[0][1]]-R[ms[0][0]])!=2:return a
 for m in sorted(ms,key=lambda m:-cv(b,m)):
  v=-q(ap(b,m),-s,-be,-a,qd-1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,c):
 N[0]+=1
 if N[0]>LIM:raise RuntimeError
 if c>=40:return 0
 if d<=0:return q(b,s,a,be,8)
 k=(tuple(b),s,d);e=TT.get(k);tm=e[3]if e else None
 if e and e[1]>=d and(e[2]==0 or e[2]==1 and e[0]>=be or e[2]==2 and e[0]<=a):return e[0]
 ms=gn(b,s)
 if not ms:return-10000-d
 a0=a;bm=None;bv=-10**9
 for m in sorted(ms,key=lambda m:(m!=tm,m!=KL.get(d),-cv(b,m)if abs(R[m[1]]-R[m[0]])==2 else 0)):
  v=-sr(ap(b,m),-s,d-1,-be,-a,c+1 if abs(R[m[1]]-R[m[0]])<2 else 0)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:KL[d]=m;break
 TT[k]=(bv,d,0 if a0<bv<be else 1 if bv>=be else 2,bm)
 return bv
def ch(pos,legal):
 w=pos.split();b=ps(pos);s=1 if w[1]=='b' else -1;c=int(w[2])
 if len(legal)==1:return legal[0]
 ms=[pm(m) for m in legal]
 best=legal[0];N[0]=0;TT.clear();KL.clear()
 for D in range(1,17):
  try:
   sc=sorted(((-sr(ap(b,m),-s,D-1,-10**9,10**9,c+1 if abs(R[m[1]]-R[m[0]])<2 else 0),m)for m in ms),reverse=True)
   ms=[m for _,m in sc];best=st(ms[0])
  except RuntimeError:break
 return best if best in legal else legal[0]
def post(p,body):
 r=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r,timeout=120) as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g.get("status")=="your_move":
  try:g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
  except urllib.error.HTTPError:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
