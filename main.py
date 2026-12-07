import json,os,urllib.request as U
def I(r,f):return 4*r+(f-r%2)//2 if 0<=r<8 and 0<=f<8 else-1
ST=[]
for s in range(32):
 r,p=divmod(s,4);f=2*p+r%2
 ST.append([I(r+dr,f+df)for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))])
PS=tuple(ord(c)+40 for c in"@@@@>>>>ADDAEHHEJMMJPPPPZZZZ<<<<")
KV=225;MATE=100000;LIMIT=7500;N=0;TT={}
X=Exception
def B(x):
 while x:i=x.bit_length()-1;yield i;x^=1<<i
def E(st):
 a,b,c,d=st;s=KV*(b.bit_count()-d.bit_count())
 for i in B(a):s+=PS[i]
 for i in B(c):s-=PS[31-i]
 for i in B(b):s+=(min(PS[i],PS[31-i])-100)*2
 for i in B(d):s-=(min(PS[i],PS[31-i])-100)*2
 return s
def CP(s,men,kin,em,ek,occ,king,side,path,out):
 en=em|ek;bs=1<<s
 for d in(0,1,2,3)if king else((0,1)if side==0 else(2,3)):
  m=ST[s][d]
  if m<0 or not en>>m&1:continue
  l=ST[m][d]
  if l<0 or occ>>l&1:continue
  bm=1<<m;bl=1<<l;nem,nek=em&~bm,ek&~bm;bb=[men,kin];bb[king]^=bs+bl;nmen,nkin=bb
  p2=path+(l,)
  if not king and(l>27 if side==0 else l<4):out.append((nmen,nkin,nem,nek,p2));continue
  n=len(out)
  CP(l,nmen,nkin,nem,nek,occ&~bm&~bs|bl,king,side,p2,out)
  if len(out)==n:out.append((nmen,nkin,nem,nek,p2))
def G(st,side,co=0):
 men,kin,em,ek=st if side==0 else st[2:]+st[:2]
 occ=sum(st);raw=[];out=[]
 for pc,kg in((men,0),(kin,1)):
  for s in B(pc):CP(s,men,kin,em,ek,occ,kg,side,(s,),raw)
 if raw:
  for nmen,nkin,nem,nek,path in raw:
   g=(em&~nem)|(ek&~nek);cap=100*(g.bit_count()+(ek&g).bit_count())
   z=(nmen,nkin,nem,nek)
   out.append((cap*16,z if side==0 else z[2:]+z[:2],path,1))
  out.sort(key=lambda m:-m[0]);return out
 if co:return out
 W=PS if side==0 else PS[::-1]
 for s in B(men):
  for dd in(0,1)if side==0 else(2,3):
   t=ST[s][dd]
   if t>=0 and not occ>>t&1:
    pr=t>27 if side==0 else t<4
    nm,nk=(men&~(1<<s),kin|(1<<t))if pr else(men&~(1<<s)|(1<<t),kin)
    z=(nm,nk,em,ek)
    out.append((W[t]-W[s]+(5000 if pr else 0),z if side==0 else z[2:]+z[:2],(s,t),0))
 for s in B(kin):
  for dd in(0,1,2,3):
   t=ST[s][dd]
   if t>=0 and not occ>>t&1:
    z=(men,kin&~(1<<s)|(1<<t),em,ek)
    out.append((0,z if side==0 else z[2:]+z[:2],(s,t),0))
 return out
def Q(st,side,alpha,beta,ncp):
 global N;N+=1
 if N>LIMIT:raise X
 ms=G(st,side,1)
 if not ms:
  v=E(st);v-=v*max(0,ncp-16)//24;return v if side==0 else-v
 best=-MATE
 for _,nst,_,_ in ms:
  v=-Q(nst,1-side,-beta,-alpha,0)
  if v>best:
   best=v;alpha=max(alpha,v)
   if alpha>=beta:break
 return best
def S(st,side,depth,alpha,beta,ply,ncp):
 global N;N+=1
 if N>LIMIT:raise X
 if ncp>=40:return 0
 if depth<=0:return Q(st,side,alpha,beta,ncp)
 key=(st,side)
 ed,ev,ef,tm=TT.get(key)or(0,0,0,None)
 if ed>=depth:
  if ef==0:return ev
  if ef==1:alpha=max(alpha,ev)
  else:beta=min(beta,ev)
  if alpha>=beta:return ev
 moves=G(st,side)
 if not moves:return-MATE+ply
 moves.sort(key=lambda m:(m[1]==tm,m[0]),reverse=True)
 best=-MATE;bs=None;a0=alpha
 for _,nst,_,iscap in moves:
  v=-S(nst,1-side,depth-1,-beta,-alpha,ply+1,0 if iscap else ncp+1)
  if v>best:
   best=v;bs=nst;alpha=max(alpha,v)
   if alpha>=beta:break
 TT[key]=(depth,best,1 if best>=beta else 2 if best<=a0 else 0,bs)
 return best
def C(st,side,ncp,legal):
 global N
 by={"".join("abcdefgh"[2*(i%4)+((i//4)&1)]+str(i//4+1)for i in pth):(nst,isc)for _,nst,pth,isc in G(st,side)}
 legal=[m for m in legal if m in by]
 if not legal:return None
 if len(legal)==1:return legal[0]
 if len(TT)>2e5:TT.clear()
 bm=legal[0];depth=1
 while depth<=40:
  N=0
  try:
   al=-MATE;cur=bm
   for ms in legal:
    nst,isc=by[ms]
    v=-S(nst,1-side,depth-1,-MATE,-al,1,0 if isc else ncp+1)
    if v>al:al=v;cur=ms
   bm=cur
  except X:break
  depth+=1
 return bm
def P(pos):
 q=pos.split();v=[0,0,0,0]
 for i,ch in enumerate(q[0]):
  if ch!=".":v["bBwW".find(ch)]|=1<<i
 return tuple(v),q[1]!="b",int(q[2])
u=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):return json.load(U.urlopen(U.Request(u+p,json.dumps(b).encode())))
g=post("/game",{})
while g["status"]!="done":
 while g["status"]=="your_move":
  st,sd,nc=P(g["position"])
  g=post("/move",{"game":g["game"],"move":C(st,sd,nc,g["legal_moves"])or g["legal_moves"][0]})
 g=post("/game",{})
