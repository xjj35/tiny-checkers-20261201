import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
NM={};ST=[[-1]*4 for _ in range(32)];JU=[[-1]*4 for _ in range(32)]
RQ=[q//4 for q in range(32)];FQ=[(q%4)*2+q//4%2 for q in range(32)]
for q in range(32):
 NM[chr(97+FQ[q])+str(RQ[q]+1)]=q
 for d,(a,f) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r=RQ[q]+a;g=FQ[q]+f
  if 0<=r<8 and 0<=g<8:ST[q][d]=r*4+g//2
  r+=a;g+=f
  if 0<=r<8 and 0<=g<8:JU[q][d]=r*4+g//2
MP=[0]*32;KP=[0]*32;AD=[0,0,2,4,7,11,16,0]
for q in range(32):
 r=RQ[q];f=FQ[q];m=AD[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 MP[q]=m;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
CR=[0xF0000000,15]
def P(t):
 b=w=k=0;p=t.split()
 for i,c in enumerate(p[0]):
  if c=='.':continue
  if c in'bB':b|=1<<i
  else:w|=1<<i
  if c.isupper():k|=1<<i
 return b,w,k,1 if p[1]=='w' else 0
DD=[(0,1),(2,3),(0,1,2,3),(0,1,2,3)]
def J(R,st,q,kg,oc,th,tk,s):
 a=0
 for d in DD[kg*2+s]:
  l=JU[q][d]
  if l<0 or oc>>l&1:continue
  m=ST[q][d]
  if not th>>m&1:continue
  a=1;z=tk|1<<m
  if not kg and CR[s]>>l&1:R.append((st,l,z,1))
  else:J(R,st,l,kg,oc&~(1<<m),th&~(1<<m),z,s)
 if not a and tk:R.append((st,q,tk,0))
def G(b,w,k,s,c=0):
 u=b if s==0 else w;t=w if s==0 else b;o=u|t;R=[]
 ps=[];v=u
 while v:
  x=v&-v;q=x.bit_length()-1;v-=x;ps.append(q);J(R,q,q,k>>q&1,o&~(1<<q),t,0,s)
 if R or c:return R
 for q in ps:
  kg=k>>q&1
  for d in DD[kg*2+s]:
   y=ST[q][d]
   if y>=0 and not o>>y&1:R.append((q,y,0,1 if not kg and CR[s]>>y&1 else 0))
 return R
def A(b,w,k,s,m):
 f,t,c,r=m;kg=k>>f&1
 if s==0:b=b&~(1<<f)|1<<t;w&=~c
 else:w=w&~(1<<f)|1<<t;b&=~c
 k=k&~c&~(1<<f)
 if kg or r:k|=1<<t
 return b,w,k,1-s
def E(b,w,k,s):
 m=p=0
 for x,sg in((b,1),(w,-1)):
  while x:
   y=x&-x;q=y.bit_length()-1;x-=y;z=q if sg>0 else 31-q
   if k>>q&1:m+=sg*130;p+=sg*KP[z]
   else:m+=sg*100;p+=sg*MP[z]
 c=b.bit_count()+w.bit_count();v=m+p+m*(24-c)//96
 return v if s==0 else -v
LIM=[7000];ND=[0];TT={};KL=[[0,0] for _ in range(128)]
class AB(Exception):pass
def S(b,w,k,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM[0]:raise AB
 ky=(b,w,k,s);e=TT.get(ky)
 if e and e[0]>=d:
  sc,fl,mv=e[1],e[2],e[3]
  sc-=pl if sc>90000 else -pl if sc<-90000 else 0
  if fl==1:return sc
  if fl==2 and sc>a:a=sc
  elif fl==3 and sc<be:be=sc
  if a>=be:return sc
 ms=G(b,w,k,s)
 if not ms:return -99999+pl
 if d<=0 and not ms[0][2]:return E(b,w,k,s)
 def ky2(m):
  v=100*m[2].bit_count()+80*(m[2]&k).bit_count()
  if e and m==e[3]:v+=1000000
  if m[3]:v+=500
  if m in KL[pl]:v+=400
  return v
 ms.sort(key=ky2,reverse=True);a0=a;bs=-10**9;bm=None
 for m in ms:
  nb,nw,nk,ns=A(b,w,k,s,m);sc=-S(nb,nw,nk,ns,d-1,-be,-a,pl+1)
  if sc>bs:bs=sc;bm=m
  if bs>a:a=bs
  if a>=be:
   if not m[2] and KL[pl][0]!=m:KL[pl][1]=KL[pl][0];KL[pl][0]=m
   break
 TT[ky]=(d,bs+pl if bs>90000 else bs-pl if bs<-90000 else bs,3 if bs<=a0 else 2 if bs>=be else 1,bm)
 return bs
def CH(pos,legal):
 b,w,k,s=P(pos);ms=G(b,w,k,s)
 def cs(p):
  c=0
  for x,y in zip(p,p[1:]):
   if abs(RQ[x]-RQ[y])==2:c|=1<<((RQ[x]+RQ[y])//2*4+(FQ[x]+FQ[y])//4)
  return c
 lg={}
 for t in legal:
  p=tuple(NM[t[i:i+2]] for i in range(0,len(t),2));lg[(p[0],p[-1],cs(p))]=t
 ms=[m for m in ms if(m[0],m[1],m[2])in lg]
 if not ms:return legal[0]
 if len(ms)==1:return lg[(ms[0][0],ms[0][1],ms[0][2])]
 if len(TT)>2e5:TT.clear()
 ND[0]=0;best=None;LIM[0]=min(14000,6000+(24-b.bit_count()-w.bit_count())*600)
 for d in range(1,16):
  try:
   if best:ms.sort(key=lambda m:m!=best)
   bs=-10**9
   for m in ms:
    nb,nw,nk,ns=A(b,w,k,s,m);sc=-S(nb,nw,nk,ns,d-1,-10**9,-bs,1)
    if sc>bs:bs=sc;best=m
  except AB:break
 best=best or ms[0]
 return lg[(best[0],best[1],best[2])]
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":CH(g["position"],g["legal_moves"])})
