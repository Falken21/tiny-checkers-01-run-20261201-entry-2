import json,os,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
G=range(32)
F='abcdefgh'
R=[i>>2 for i in G]
C=[(i&3)*2+(i>>2&1) for i in G]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in G:
 for d in range(4):
  a=(1,-1)[d>1];b=(-1,1)[d%2];r,w=R[i]+a,C[i]+b
  if 0<=r<8 and 0<=w<8:S[i][d]=r*4+(w>>1)
  r+=a;w+=b
  if 0<=r<8 and 0<=w<8:J[i][d]=r*4+(w>>1)
PM=[];PK=[]
for i in G:
 r,w=R[i],C[i];PM.append(6*r+(4 if 2<=r<=5 and 2<=w<=5 else 0)-(2 if w%7==0 else 0)+(8 if r==6 or r==0 and w%4==2 else 4 if r==0 and w==4 else 0));PK.append(3*(min(w,7-w)+min(r,7-r))-6)
def ev(B):
 t=0
 for i,v in enumerate(B):
  if v>0:t+=(100+PM[i])if v==1 else 300+PK[i]
  elif v<0:t-=(100+PM[31-i])if v==-1 else 300+PK[31-i]
 return t
DS={1:(0,1),-1:(2,3)}
def jp(B,s,q,p,path,taken,out):
 any=False
 for d in DS.get(p,(0,1,2,3)):
  m=S[q][d];l=J[q][d]
  if l<0 or B[l] or B[m]*s>=0:continue
  any=True;v=B[m];B[m]=0;B[q]=0;B[l]=p;path.append(l);taken.append(m)
  if R[l]==(7 if p>0 else 0):out.append((tuple(path),tuple(taken),True))
  else:jp(B,s,l,p,path,taken,out)
  path.pop();taken.pop();B[m]=v;B[l]=0;B[q]=p
 if not any and taken:out.append((tuple(path),tuple(taken),False))
def gn(B,s):
 out=[]
 for i,v in enumerate(B):
  if v*s>0:jp(B,s,i,v,[i],[],out)
 if out:return out,True
 for i,v in enumerate(B):
  if v*s<=0:continue
  for d in DS.get(v,(0,1,2,3)):
   t=S[i][d]
   if t>=0 and not B[t]:out.append(((i,t),(),R[t]==(7 if v>0 else 0)))
 return out,False
def mk(B,m):
 p=m[0];v=B[p[0]];B[p[0]]=0;tv=[]
 for t in m[1]:tv.append(B[t]);B[t]=0
 B[p[-1]]=v*2 if m[2] else v
 return v,tv
def un(B,m,sv):
 p=m[0];B[p[0]]=sv[0]
 for t,v in zip(m[1],sv[1]):B[t]=v
 B[p[-1]]=0
class AB(Exception):pass
N=0;TT={};KL=[[0,0] for _ in range(128)];HS=[0]*2048;GP=0;BUD=12500
def sr(B,s,d,a,b,pl,q):
 global N;N+=1
 if N>BUD:raise AB
 if q>=40 or GP+pl>=400:return 0
 ms,cap=gn(B,s)
 if not ms:return pl-99900
 if pl>90 or d<=0 and not cap:return ev(B)*s
 k=(tuple(B),s,q);e=TT.get(k);ttm=e[3]if e else None
 if e and e[0]>=d and(e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a):return e[2]
 def osc(m):
  if m==ttm:return 1<<30
  if m[1]:return 100000+sum(300 if abs(B[t])==2 else 100 for t in m[1])+(500 if m[2] else 0)
  z=m[0][0]*32+m[0][-1]
  return 50000 if z==KL[pl][0] else 40000 if z==KL[pl][1] else min(HS[(s<0)*1024+z],30000)
 ms.sort(key=osc,reverse=True)
 best=-1000000;bm=ms[0];a0=a
 for i,m in enumerate(ms):
  sv=mk(B,m);q2=0 if m[1] else q+1
  if i==0:sc=-sr(B,-s,d-1,-b,-a,pl+1,q2)
  else:
   sc=-sr(B,-s,d-1,-a-1,-a,pl+1,q2)
   if a<sc<b:sc=-sr(B,-s,d-1,-b,-a,pl+1,q2)
  un(B,m,sv)
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=b:
   if not m[1] and not m[2]:
    z=m[0][0]*32+m[0][-1];KL[pl][1]=KL[pl][0];KL[pl][0]=z;HS[(s<0)*1024+z]+=d*d+1
   break
 TT[k]=(d,2 if best<=a0 else 1 if best>=b else 0,best,bm)
 return best
def ch(B,s,q0):
 global N;N=0
 ms,_=gn(B,s)
 if len(ms)==1:return ms[0]
 order=ms[:];best=ms[0]
 for d in range(1,65):
  try:
   scs=[];a=-1000000
   for idx,m in enumerate(order):
    sv=mk(B,m);q2=0 if m[1] else q0+1
    if idx==0:sc=-sr(B,-s,d-1,-1000000,-a,1,q2)
    else:
     sc=-sr(B,-s,d-1,-a-1,-a,1,q2)
     if sc>a:sc=-sr(B,-s,d-1,-1000000,-a,1,q2)
    un(B,m,sv);scs.append((sc,m))
    if sc>a:a=sc
   scs.sort(reverse=True);order=[m for _,m in scs];best=order[0]
   if scs[0][0]>90000:break
  except AB:break
 return best
def po(p,body):
 try:return json.load(u.urlopen(u.Request(U+p,data=json.dumps(body).encode())))
 except Exception:return None
while True:
 g=po('/game',{})
 if not g or g['status'][0]=='d':break
 TT.clear();KL=[[0,0] for _ in range(128)];HS=[0]*2048
 while g and g['status'][0]=='y':
  p=g['position'].split();B=[[0,1,2,-1,-2]['.bBwW'.index(c)]for c in p[0]];s=1 if p[1]=='b' else-1;GP=g['plies']
  try:m=ch(B,s,int(p[2]))
  except Exception:m=None
  txt=''.join(F[C[x]]+str(R[x]+1)for x in m[0])if m else g['legal_moves'][0]
  if txt not in g['legal_moves']:txt=g['legal_moves'][0]
  h=po('/move',{'game':g['game'],'move':txt})or po('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  g=h
