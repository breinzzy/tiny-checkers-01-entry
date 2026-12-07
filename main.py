#N=6000
import json,os,base64
from urllib.request import*
N=6000;M=100000;S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=1-(d>1)*2;b=(d%2)*2-1;x,y=r+a,f+b
  if 0<=x<8>y>=0:S[q*4+d]=x*4+(y>>1);x+=a;y+=b
  if 0<=x<8>y>=0:J[q*4+d]=x*4+(y>>1)
q=base64.b85decode("l4zTGcWsnzpmU9eZFrh*sc4B=%WI{0rgd&-a)g>>ja`goa)gv~k9&t|a(kJyr)_w1a)^v+mvwq~b&8c~hiQR)b&i&Aig|o)c!-sZjCXNqafFp@h=^uletedHfLwfbd4`o`g=vyzcZ8TugL!6idyJNaiDO}SfQ*=gdXSokd5W2Ff`eOWdV`i|fM|w{d4-p1fN61Le|?sCeVKG>et(#Ef@q3ge}I;HgI;lEeTJ53eSLvyfoPqPWnE=&eutTRfq!djeu0;6fnk4FdwP{(gKTkofq<5ee`<bpdv%p`e1(O4eu0&7fqQI$dwG;+iEDm(i*b&Id~I}#espneb7^*AgLrR-b!T#4a&vBtZC`tDc}s9!d}3{9g??&naBp;qbariGb9Q`IY+-C^a(97Rd1Y;Aba{hyeT8anaA<UTfOc(RbarHCcyVloc5Q-pcx-ENesgDSg?egjbZ32sesOGdc6oYqesF7Ye{z6)gMemsj%aUik8)#dd4h#@g>Pzjb$MWlfpckadvbblcZO(cdU$bqg@kBNbZ&8MieqbZcv)z4h=XW+e3EN<f0AQwhlNjTjbvm|bBJ$vhm2=>Ut4T)h=pokerI=cjfQ4ek#bmRl>uLIY=3NlhN@U_VR>qVhMHr8d2Wzym3nGmwrxIXBc=Zz");T=[sum(q[i*8+j]<<(20*j)for j in range(8))for i in range(64)];O=0x1fee020590202501fc901fef01ff101ff102012;Y=[(q[512+j]-128)*0.03168 for j in range(8)];Z=-404.6
class E:
 def __init__(s):s.n=0;s.a=0;s.t={};s.B=s.W=s.K=0;s.s=0
 def g(s):
  v,w=(s.B,s.W)if s.s==0 else(s.W,s.B);o=v|w;c=15<<28*(1-s.s);m=[];n=[];x=v
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;k=(s.K>>q)&1;f,t=((0,1),(2,3),(0,3),(0,3))[k*2+s.s];s.j(q,q,k,f,t,o&~l,w,0,c,m)
   for d in range(f,t+1):
    y=S[q*4+d]
    if y>=0 and not(o>>y)&1:n.append(q|(y<<5)|((not k and(c>>y)&1)<<10))
  return m or n
 def j(s,a,q,k,f,t,o,w,n,c,m):
  z=0
  for d in range(f,t+1):
   u=q*4+d;y=J[u]
   if y<0 or(o>>y)&1:continue
   e=S[u]
   if not(w>>e)&1:continue
   z=1;v=n|(1<<e)
   if not k and(c>>y)&1:m.append(a|(y<<5)|(v<<11)|(1<<10))
   else:s.j(a,y,k,f,t,o&~(1<<e),w&~(1<<e),v,c,m)
  if not z and n:m.append(a|(q<<5)|(n<<11))
 def mk(s,m):
  f=m&31;t=(m>>5)&31;c=(m>>11);st=(s.B,s.W,s.K,s.s);k=(s.K>>f)&1
  if s.s==0:s.B=s.B^(1<<f)|(1<<t);s.W&=~c
  else:s.W=s.W^(1<<f)|(1<<t);s.B&=~c
  h=s.K&~c
  if k:h=h^(1<<f)|(1<<t)
  elif(m>>10)&1:h|=1<<t
  s.K=h;s.s^=1;return st
 def un(s,st):s.B,s.W,s.K,s.s=st
 def ev(s):
  a=O;S=0
  for B,g in((s.B,0),(s.W,32)):
   x=B
   while x:
    l=x&-x;qq=l.bit_length()-1;x^=l;k=(s.K>>qq)&1;a+=T[qq+g]*(1+k);S+=1+k
  h=0
  for j in range(8):
   v=(a&1048575)-8192-128*S;a>>=20
   if v>0:h+=v*Y[j]
  r=int(h+Z)
  return r if s.s==0 else-r
 def sr(s,d,a,b,p):
  s.n+=1
  if s.n>=s.b:s.a=1;return 0
  mv=s.g()
  if not mv:return -M+p
  if d<=0 and not(mv[0]>>11):return s.ev()
  k=(s.B,s.W,s.K,s.s);e=s.t.get(k);tm=0
  if e:
   x,dp,fl,tm=e
   if dp>=d and(fl==0 or(fl==2 and x>=b)or(fl==1 and x<=a)):return x
  o=sorted(mv,key=lambda m:(-(m==tm),-((m>>11).bit_count()),-(m>>10)));a0=a;be=-M;bm=0
  for m in o:
   st=s.mk(m);sc=-s.sr(d-1,-b,-a,p+1)
   s.un(st)
   if s.a:return 0
   if sc>be:be=sc;bm=m
   a=max(a,sc)
   if a>=b:break
  s.t[k]=(be,d,(be>=b)*2+(be<=a0),bm);return be
 def rt(s,lg):
  if len(lg)==1:return lg[0]
  od=lg;sc={}
  for d in range(32):
   s.n=0;s.a=0;s.b=N;a=-M
   for m in od:
    st=s.mk(m);sc[m]=-s.sr(d,-M,-a,1);s.un(st)
    if s.a:break
    if sc[m]>a:a=sc[m]
   if s.a:break
   od.sort(key=lambda m:-sc[m]);be=od[0]
   if sc[be]>=M-256:break
  return be
def ps(s):
 B=W=K=0
 for i,ch in enumerate(s[:32]):
  if ch in"bB":B|=1<<i
  elif ch in"wW":W|=1<<i
  if ch in"BW":K|=1<<i
 return B,W,K,s[33]!="b"
def pk(t,K,sd):
 ss=[(int(r)-1)*4+((ord(f)-97)>>1) for f,r in zip(t[::2],t[1::2])];c=0
 for a,b in zip(ss,ss[1:]):
  ra,fa=a>>2,(a&3)*2+(a>>2&1);rb,fb=b>>2,(b&3)*2+(b>>2&1)
  if abs(rb-ra)==2:c|=1<<((ra+rb)//2*4+(fa+fb)//4)
 f2=ss[0];t2=ss[-1];k=(K>>f2)&1
 return f2|(t2<<5)|(c<<11)|((not k and(t2>=28 if sd==0 else t2<4))<<10)
def post(p,b):
 return json.load(urlopen(Request(os.environ["MAKEFUN_ENV_URL"]+p,json.dumps(b).encode())))
e=E()
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos=g["position"];B,W,K,sd=ps(pos);e.B,e.W,e.K,e.s=B,W,K,sd;lg=g["legal_moves"];mp={pk(t,K,sd):t for t in lg}
  g=post("/move",{"game":g["game"],"move":mp.get(e.rt(list(mp)),lg[0])})
