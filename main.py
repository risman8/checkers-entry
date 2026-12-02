import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("x")
def R(a,b):
 r=u.Request(U+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r)as x:return json.load(x)
A=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in range(32)]
Y={n:i for i,n in enumerate(A)}
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
S=[];W=[]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2;a=[];b=[]
 for dr,df in D:
  q,w=r+dr,f+df;a.append(q*4+(w-q%2)//2 if 0<=q<8 and 0<=w<8 and(w-q%2)%2==0 else-1)
  q,w=r+2*dr,f+2*df;b.append(((r+dr)*4+((f+df)-(r+dr)%2)//2,q*4+(w-q%2)//2)if 0<=q<8 and 0<=w<8 and(w-q%2)%2==0 else None)
 S.append(a);W.append(b)
V=[0,100,300,100,300]
P=[0,0,0,0,1,1,1,2,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13]
G=[0,0,0,0,1,2,2,1,1,3,4,3,2,4,5,4,2,4,5,4,3,4,4,3,1,2,2,1,0,0,0,0]
C=[0];B=36000;T={};L=[[None,None]for _ in range(64)]
def e(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+P[i]*3
  elif p==2:s+=300+G[i]*2
  elif p==3:s-=100+P[31-i]*3
  elif p==4:s-=300+G[31-i]*2
 return s
def j(b,d,s,t,c,o):
 q=b[s];w=range(4)if q in(2,4)else(range(2)if d==0 else range(2,4));m=0
 for a in w:
  g=W[s][a]
  if g:
   x,y=g;z=b[x]
   if z and(z-1)//2!=d and b[y]==0:
    b[y],b[x],b[s]=q,0,0
    if(d==0 and q==1 and y>=28)or(d==1 and q==3 and y<4):
     b[y]=q+1;o.append((t+(y,),c+V[z]));b[y],b[x],b[s]=0,z,q
    else:j(b,d,y,t+(y,),c+V[z],o);b[y],b[x],b[s]=0,z,q
    m=1
 if not m and len(t)>1:o.append((t,c))
def M(b,d):
 o=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==d:j(b,d,s,(s,),0,o)
 if o:return o
 for s,p in enumerate(b):
  if p and(p-1)//2==d:
   for a in(range(4)if p in(2,4)else(range(2)if d==0 else range(2,4))):
    t=S[s][a]
    if t>=0 and b[t]==0:o.append(((s,t),0))
 return o
def v(b,t):
 s=t[0];p=b[s];k=[];b[s]=0
 for y in t[1:]:
  if abs(y-s)>5:
   r1,f1=s//4,(s%4)*2+(s//4)%2;r2,f2=y//4,(y%4)*2+(y//4)%2;h=(r1+r2)//2*4+((f1+f2)//2-((r1+r2)//2)%2)//2;k.append((h,b[h]));b[h]=0
  s=y
 c=(p==1 and s>=28)or(p==3 and s<4);b[s]=p+1 if c else p
 return(t[0],s,k,c,p)
def x(b,z):
 a,s,k,c,p=z;b[s]=0
 for q,w in k:b[q]=w
 b[a]=p
def q(b,d,a,y,n):
 C[0]+=1
 if n>=40:return 0
 w=(e(b)if d==0 else-e(b))+4
 if w>=y:return y
 if w>a:a=w
 o=[z for z in M(b,d)if z[1]]
 if not o:return a
 o.sort(key=lambda z:-z[1])
 for t,_ in o:
  z=v(b,t);r=-q(b,1-d,-y,-a,0);x(b,z)
  if r>a:a=r
  if a>=y:break
 return a
def s(b,d,h,a,y,n,l=0):
 C[0]+=1
 if n>=40:return 0
 if h<=0:return q(b,d,a,y,n)
 k=(tuple(b),d,h);w=T.get(k);tb=None
 if w:
  f,r,tb=w
  if f==0:return r
  if f==1 and r>=y:return r
  if f==2 and r<=a:return r
 o=M(b,d)
 if not o:return-10000+12-h
 o.sort(key=lambda z:-z[1]*10-(100000 if tb and z[0]==tb else 5000 if z[0] in L[l] else 0))
 r=-10**9;z2=None;a0=a
 for t,_ in o:
  z=v(b,t);w2=-s(b,1-d,h-1,-y,-a,0 if z[2] else n+1,l+1);x(b,z)
  if w2>r:r,z2=w2,t
  if r>a:a=r
  if a>=y:
   if _==0 and l<64:L[l][1]=L[l][0];L[l][0]=t
   break
 T[k]=(1 if r>=y else 2 if r<=a0 else 0,r,z2)
 return r
def c(o,l):
 w=o.split();b=[0]*32
 for i,a in enumerate(w[0]):b[i]={'.':0,'b':1,'B':2,'w':3,'W':4}[a]
 d=0 if w[1]=='b' else 1;n=int(w[2])
 if len(l)==1:return l[0]
 r=[]
 for m in l:r.append(tuple(Y[m[i:i+2]]for i in range(0,len(m),2)))
 C[0]=0;T.clear()
 for _ in range(64):L[_]=[None,None]
 z=r[0];z2=-10**9;f={t:0 for t in r};h=1
 while C[0]<B and h<=14:
  r.sort(key=lambda t:-f.get(t,0))
  z3,z4=z,-10**9;a=-10**9
  for t in r:
   u=v(b,t);w2=-s(b,1-d,h-1,-10**9,-a,0 if u[2] else n+1);x(b,u);f[t]=w2
   if w2>z4:z4,z3=w2,t
   if w2>a:a=w2
   if C[0]>=B:break
  if C[0]<B:z,z2=z3,z4
  h+=1
 return''.join(A[i]for i in z)
while 1:
 g=R("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=R("/move",{"game":g["game"],"move":c(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
