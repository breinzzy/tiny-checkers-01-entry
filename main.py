import json,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
N=6000;M=10**5;A=0,0,2,4,7,11,16,0
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
class E:
 def __init__(s):s.n=0;s.a=0;s.t={};s.B=s.W=s.K=0;s.s=0;s.q=0;s.p=0
 def g(s):
  v=s.B if s.s==0 else s.W;w=s.W if s.s==0 else s.B;o=v|w;c=0xF0000000 if s.s==0 else 15;m=[];n=[];x=v
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;k=(s.K>>q)&1;f,t=(0,3) if k else ((0,1) if s.s==0 else (2,3));s.j(q,q,k,f,t,o&~l,w,0,c,m)
   for d in range(f,t+1):
    y=S[q*4+d]
    if y>=0 and not(o>>y)&1:n.append(q|(y<<5)|((not k and(c>>y)&1)<<10))
  return m or n
 def j(s,a,q,k,f,t,o,w,n,c,m):
  z=0
  for d in range(f,t+1):
   y=J[q*4+d]
   if y<0 or(o>>y)&1:continue
   e=S[q*4+d]
   if not(w>>e)&1:continue
   z=1;v=n|(1<<e)
   if not k and(c>>y)&1:m.append(a|(y<<5)|(v<<11)|(1<<10))
   else:s.j(a,y,k,f,t,o&~(1<<e),w&~(1<<e),v,c,m)
  if not z and n:m.append(a|(q<<5)|(n<<11))
 def mk(s,m):
  f=m&31;t=(m>>5)&31;c=(m>>11);st=(s.B,s.W,s.K,s.s,s.q);k=(s.K>>f)&1
  if s.s==0:s.B=(s.B^(1<<f))|(1<<t);s.W&=~c
  else:s.W=(s.W^(1<<f))|(1<<t);s.B&=~c
  h=s.K&~c
  if k:h=(h^(1<<f))|(1<<t)
  elif(m>>10)&1:h|=1<<t
  s.K=h;s.q=0 if c else s.q+1;s.s^=1;s.p+=1;return st
 def un(s,st):s.B,s.W,s.K,s.s,s.q=st;s.p-=1
 def ev(s):
  a=p=0
  for B,g in((s.B,1),(s.W,-1)):
   x=B
   while x:
    l=x&-x;q=l.bit_length()-1;x^=l;z=q if g>0 else 31-q;r=z>>2;f=(z&3)*2+(r&1)
    if(s.K>>q)&1:a+=200*g;p+=g*(3*(min(f,7-f)+min(r,7-r))-6)
    else:a+=100*g;p+=g*(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+((0,0,8,0,4,0,8,0)[f] if r==0 else 0))
  n=s.B.bit_count()+s.W.bit_count();v=a+p+(a*(24-n))//96
  return v if s.s==0 else -v
 def sr(s,d,a,b,p):
  s.n+=1
  if s.n>=s.b:s.a=1;return 0
  if s.q>=40:return 0
  mv=s.g()
  if not mv:return -M+p
  if s.p>=400:return 0
  cp=mv[0]>>11
  if d<=0 and not cp:return s.ev()
  k=(s.B,s.W,s.K,s.s,s.q);e=s.t.get(k);tm=0
  if e:
   x,dp,fl,tm=e
   if dp>=d:
    y=x-p if x>M-256 else x+p if x<-M+256 else x
    if fl==1 or(fl==2 and y>=b)or(fl==3 and y<=a):return y
  o=sorted(mv,key=lambda m:-((1<<30) if m==tm else(1<<29)+c.bit_count()*16+((c&s.K).bit_count())*8+((m>>10)&1) if(c:=m>>11) else(1<<28) if(m>>10)&1 else 0));a0=a;be=-M-1;bm=mv[0]
  for i,m in enumerate(o):
   c=(m>>11);st=s.mk(m)
   if i==0:sc=-s.sr(d-1,-b,-a,p+1)
   else:
    sc=-s.sr(d-1,-a-1,-a,p+1)
    if not s.a and a<sc<b:sc=-s.sr(d-1,-b,-a,p+1)
   s.un(st)
   if s.a:return 0
   if sc>be:be=sc;bm=m
   if sc>a:a=sc
   if a>=b:
    break
  z=be+p if be>M-256 else be-p if be<-M+256 else be
  s.t[k]=(z,d,3 if be<=a0 else 2 if be>=b else 1,bm);return be
 def rt(s,lg):
  if len(lg)==1:return lg[0]
  od=list(lg);sc={};be=od[0]
  for d in range(1,33):
   s.n=0;s.a=0;s.b=10**9 if d==1 else N;a=-M-1
   for m in od:
    st=s.mk(m);sc[m]=-s.sr(d-1,-M-1,-a,1);s.un(st)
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
 return B,W,K,0 if s[33]=="b" else 1,int(s[35:])
def pk(t,K,sd):
 ss=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1) for i in range(0,len(t),2)];c=0
 for a,b in zip(ss,ss[1:]):
  ra,fa=a>>2,(a&3)*2+(a>>2&1);rb,fb=b>>2,(b&3)*2+(b>>2&1)
  if abs(rb-ra)==2:c|=1<<((ra+rb)//2*4+((fa+fb)//2>>1))
 f2=ss[0];t2=ss[-1];k=(K>>f2)&1
 return f2|(t2<<5)|(c<<11)|((not k and((sd==0 and t2>=28)or(sd==1 and t2<4)))<<10)
def post(p,b):
 return json.load(urlopen(Request(U+p,json.dumps(b).encode())))
e=E()
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos=g["position"];B,W,K,sd,qq=ps(pos);e.B,e.W,e.K,e.s,e.q=B,W,K,sd,qq;e.p=g["plies"];lg=g["legal_moves"];mp={pk(t,K,sd):t for t in lg}
  g=post("/move",{"game":g["game"],"move":mp.get(e.rt(list(mp)),lg[0])})
