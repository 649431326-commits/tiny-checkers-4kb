# bitboard negamax checkers v2
import json,os
from urllib import request as R
DR=((1,-1),(1,1),(-1,-1),(-1,1))
def IX(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
S=[];J=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);S.append([IX(r+dr,f+df)for dr,df in DR]);J.append([IX(r+2*dr,f+2*df)for dr,df in DR])
MP=[];KP=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1)
 MP.append([0,0,3,5,9,14,20,0][r]+(4 if 2<=r<=5 and 2<=f<=5 else 0)-(2 if f in(0,7)else 0)+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0));KP.append(2*(min(f,7-f)+min(r,7-r))-4)
KV=190;TT={};ND=[0];LM=[0]
def AP(b,w,k,s,p):
 u=b if s<1 else w;t=w if s<1 else b;kg=k>>p[0]&1;cv=cc=0
 for a,c in zip(p,p[1:]):
  if abs(a//4-c//4)==2:
   m=[S[a][d]for d in range(4)if J[a][d]==c][0];cv+=KV if k>>m&1 else 100;cc+=1;t&=~(1<<m);k&=~(1<<m)
 u&=~(1<<p[0]);k&=~(1<<p[0]);u|=1<<p[-1]
 if kg or(s<1 and p[-1]>=28)or(s>0 and p[-1]<4):k|=1<<p[-1]
 return(u,t,k,cv,cc)if s<1 else(t,u,k,cv,cc)
def GN(b,w,k,s):
 u=b if s<1 else w;t=w if s<1 else b;o=b|w;cp=[];qs=[];mm=u
 while mm:
  sq=(mm&-mm).bit_length()-1;mm&=mm-1;kg=k>>sq&1
  def dfs(cs,tm,oc,pa):
   n0=len(cp)
   for d in(range(4)if kg else(0,1)if s<1 else(2,3)):
    m=S[cs][d];l=J[cs][d]
    if l<0 or oc>>l&1 or not tm>>m&1:continue
    if not kg and((s<1 and l>=28)or(s>0 and l<4)):cp.append(pa+[l])
    else:dfs(l,tm&~(1<<m),oc&~(1<<m),pa+[l])
   if len(cp)==n0 and len(pa)>1:cp.append(pa)
  dfs(sq,t,o&~(1<<sq),[sq])
  for d in(range(4)if kg else(0,1)if s<1 else(2,3)):
   to=S[sq][d]
   if to>=0 and not o>>to&1:qs.append([sq,to])
 ps=cp if cp else qs;out=[]
 for p in ps:
  nb,nw,nk,cv,cc=AP(b,w,k,s,p);out.append((nb,nw,nk,cv,cc,1 if not k>>p[0]&1 and((s<1 and p[-1]>=28)or(s>0 and p[-1]<4))else 0))
 out.sort(key=lambda z:-(z[3]+60*z[5]));return out,cp
def EV(b,w,k,nc):
 sc=pc=mt=0
 for m,sg in((b,1),(w,-1)):
  while m:
   i=(m&-m).bit_length()-1;m&=m-1;pc+=1;j=i if sg>0 else 31-i
   if k>>i&1:sc+=sg*(KV+KP[j]);mt+=sg*KV
   else:sc+=sg*(100+MP[j]);mt+=sg*100
 t=mt*(24-pc);sc+=t//96 if t>=0 else-((-t)//96)
 if nc>16:
  f=40-nc;sc=sc*f//24 if sc>=0 else-((-sc)*f//24)
 return sc
def AB(b,w,k,s,nc,d,al,be,pl):
 ND[0]+=1
 if ND[0]>LM[0]:raise StopIteration
 if nc>=40:return 0
 key=(b,w,k,s,nc);a0=al;tc=None
 if d>0:
  e=TT.get(key)
  if e:
   tc=e[3]
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:al=max(al,e[1])
    else:be=min(be,e[1])
    if al>=be:return e[1]
 mv,ic=GN(b,w,k,s)
 if not mv:return-100000+pl
 if d<=0 and(not ic or pl>36):
  v=EV(b,w,k,nc);return v if s<1 else-v
 if d>0 and tc:mv.sort(key=lambda z:(z[0],z[1],z[2])!=tc)
 best=-1e9;bc=None;nd=d-1 if d>0 else 0
 if len(mv)==1 and d>0:nd=d
 for nb,nw,nk,cv,cc,cr in mv:
  v=-AB(nb,nw,nk,1-s,0 if cc else nc+1,nd,-be,-al,pl+1)
  if v>best:best,bc=v,(nb,nw,nk)
  if v>al:
   al=v
   if al>=be:break
 if d>0:TT[key]=(d,best,1 if best>=be else 2 if best<=a0 else 0,bc)
 return best
def CH(pos,legal):
 st,sd,nc=pos.split();b=w=k=0
 for i,ch in enumerate(st):
  if ch in"bB":b|=1<<i
  if ch in"wW":w|=1<<i
  if ch in"BW":k|=1<<i
 s=sd>"b";nc=int(nc);roots=[]
 for z in legal:
  p=[(ord(z[i+1])-49)*4+(ord(z[i])-97)//2 for i in range(0,len(z),2)];nb,nw,nk,cv,cc=AP(b,w,k,s,p);roots.append((z,nb,nw,nk,cv,cc))
 if len(roots)==1:return roots[0][0]
 pc=(b|w).bit_count();LM[0]=15000 if pc<=8 else 13000 if pc<=12 else 9000 if pc<=18 else 7500;ND[0]=0;order=sorted(roots,key=lambda z:-z[4]);best=order[0][0];d=4
 while d<=40:
  a=-1e9;sc=[]
  try:
   for z,nb,nw,nk,cv,cc in order:
    v=-AB(nb,nw,nk,1-s,0 if cc else nc+1,d-1,-1e9,-a,1);sc.append((v,(z,nb,nw,nk,cv,cc)))
    if v>a:a=v
  except StopIteration:break
  sc.sort(key=lambda z:-z[0]);best=sc[0][1][0];order=[t for v,t in sc]
  if ND[0]>LM[0]*0.85:break
  d+=2
 return best
U=os.getenv("MAKEFUN_ENV_URL")
def Q(p,bd):
 return json.loads(R.urlopen(R.Request(U+p,data=json.dumps(bd).encode())).read())
last=None
while 1:
 g=Q("/game",{})
 if g["status"]=="done":break
 if g["game"]!=last:TT.clear();last=g["game"]
 while g["status"]=="your_move":g=Q("/move",{"game":g["game"],"move":CH(g["position"],g["legal_moves"])})
