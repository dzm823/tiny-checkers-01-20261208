import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
FA=0xfefefefefefefefe;FH=0x7f7f7f7f7f7f7f7f;M=(1<<64)-1
MATE=10**5
PM=[0]*64;PK=[0]*64
for s in range(64):
 r=s>>3;f=s&7;v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 v+=r==0 and(8 if f in(2,6) else 4 if f==4 else 0)
 PM[s]=v;PK[s]=3*(min(f,7-f)+min(r,7-r))-6
D=[(7,FA),(9,FH),(-7,FH),(-9,FA)]
def sh(p,s):return (p<<s)&M if s>0 else p>>-s
def txt(m):return "".join(chr(97+(s&7))+str((s>>3)+1) for s in m[4])
def parse(p):
 t=p.split();B=W=K=0
 for i,c in enumerate(t[0]):
  r=i//4;f=(i%4)*2+(r&1);q=r*8+f
  if c=="b":B|=1<<q
  elif c=="B":B|=1<<q;K|=1<<q
  elif c=="w":W|=1<<q
  elif c=="W":W|=1<<q;K|=1<<q
 return B,W,K,0 if t[1]=="b" else 1,int(t[2])
def ev(B,W,K,sd):
 a=b=c=d=0;n=0
 x=B
 while x:
  y=x&-x;x^=y;q=y.bit_length()-1
  if K&y:a+=300;c+=PK[q]
  else:a+=100;c+=PM[q]
  n+=1
 x=W
 while x:
  y=x&-x;x^=y;q=y.bit_length()-1
  if K&y:b+=300;d+=PK[q^56]
  else:b+=100;d+=PM[q^56]
  n+=1
 s=a-b+c-d;t=s+(a-b)*(24-n)//96
 return t if sd==0 else -t
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;em=~(B|W)&M;cp=[];mn=us&~K;kg=us&K
 a=(((mn&FA)<<7|(mn&FH)<<9) if sd==0 else ((mn&FH)>>7|(mn&FA)>>9))|((kg&FA)<<7|(kg&FH)<<9|(kg&FH)>>7|(kg&FA)>>9)
 a=(((a&th&FA)<<7|((a&th)&FH)<<9|((a&th)&FH)>>7|((a&th)&FA)>>9)&em)
 if a:
  p=us
  while p:
   x=p&-p;p^=x;q=x.bit_length()-1
   dfs(x,q,B,W,K,sd,us,th,cp,[q],0,bool(K&x))
  if cp:return cp,1
 qm=[];p=us
 while p:
  x=p&-p;p^=x;q=x.bit_length()-1;kg=bool(K&x)
  for s,mk in (D if kg else D[:2] if sd==0 else D[2:]):
   t=sh(x&mk,s)
   if t&em:
    z=t.bit_length()-1
    qm.append((q,z,0,(not kg)and(z>=56 if sd==0 else z<8),(q,z)))
 return qm,0
def dfs(x,st,B,W,K,sd,us,th,cp,pa,cap,kg):
 own=us^(1<<st);th2=th^cap;em2=~(own|th2)&M;aj=0
 for s,mk in (D if kg else D[:2] if sd==0 else D[2:]):
  md=sh(x&mk,s)
  if md&th2:
   ld=sh(md&mk,s)
   if ld&em2:
    aj=1;z=ld.bit_length()-1;cr=(not kg)and(z>=56 if sd==0 else z<8)
    if cr:cp.append((st,z,cap|md,1,tuple(pa+[z])))
    else:dfs(ld,st,B,W,K,sd,us,th,cp,pa+[z],cap|md,kg)
 if not aj and cap:cp.append((st,pa[-1],cap,0,tuple(pa)))
def ap(B,W,K,sd,m):
 f,t,cap,cr=m[0],m[1],m[2],m[3];fb=1<<f;tb=1<<t
 if sd==0:B=(B^fb)|tb;W&=~cap
 else:W=(W^fb)|tb;B&=~cap
 if K&fb:K=(K^fb)|tb
 elif cr:K|=tb
 K&=~cap
 return B,W,K
TT={};N=[0];KL=[0]*64
class AB(Exception):pass
def sr(B,W,K,sd,d,a,b,pl,q):
 N[0]+=1
 if N[0]>LIM:raise AB
 if q>=40:return 0,None
 ms,cp=gen(B,W,K,sd)
 if not ms:return -MATE+pl,None
 if d<=0 and not cp:return ev(B,W,K,sd),None
 k=(B,W,K,sd,q);e=TT.get(k);bm=None;a0=a;b0=b
 if e and e[0]>=d:
  if e[2]==1:return e[1],e[3]
  if e[2]==2:a=max(a,e[1])
  else:b=min(b,e[1])
  if a>=b:return e[1],e[3]
 ms.sort(key=lambda m:m[2].bit_count()*1000+(m[2]&K).bit_count()*2000+(300 if m[3] else 0)+(500 if m==KL[pl] else 0),reverse=True)
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 bs=-MATE;fl=3;bo=None
 for m in ms:
  B2,W2,K2=ap(B,W,K,sd,m)
  v,_=sr(B2,W2,K2,1-sd,d-1,-b,-a,pl+1,0 if m[2] else q+1);v=-v
  if v>bs:bs=v;bo=m
  if v>a:a=v
  if a>=b:
   if not m[2]:KL[pl]=m
   fl=2;break
 fl=1 if a0<bs<b0 else 3 if bs<=a0 else 2
 if len(TT)>1e5:TT.clear()
 TT[k]=(d,bs,fl,bo)
 return bs,bo
def choose(pos,legal,y):
 global LIM;LIM=18000 if y<15 else 9000 if y<40 else 4000
 B,W,K,sd,q=parse(pos);ms,cp=gen(B,W,K,sd)
 if len(ms)==1:return txt(ms[0])
 N[0]=0;best=ms[0]
 for d in range(1,13):
  try:
   v,bm=sr(B,W,K,sd,d,-MATE,MATE,0,q)
  except AB:break
  if bm is None:break
  best=bm
  if v>=MATE-200:break
 t=txt(best)
 return t if t in legal else legal[0]
def post(p,body):
 try:
  with u.urlopen(u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})) as s:return json.load(s)
 except Exception as e:sys.exit(e)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
 print("game",g["game"],g["level"],g["outcome"],g["reason"])
