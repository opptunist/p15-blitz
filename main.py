
import sys
GOAL=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0)
GP={v:i for i,v in enumerate(GOAL)}
# manhattan deltas precomputed per cell->goal cell
MD=[0]*16
for i in range(16):
    v=GOAL[i]
    if v:
        MD[i]=abs((i>>2)-(GP[v]>>2))+abs((i&3)-(GP[v]&3))
NB=[]
for i in range(16):
    r,c=divmod(i,4);l=[]
    if r>0:l.append(i-4)
    if r<3:l.append(i+4)
    if c>0:l.append(i-1)
    if c<3:l.append(i+1)
    NB.append(tuple(l))
def h(b):
    s=0
    for i in range(16):
        v=b[i]
        if v: s+=MD[i] if False else abs((i>>2)-(GP[v]>>2))+abs((i&3)-(GP[v]&3))
    return s
FOUND=-1;INF=10**9
def search(b,g,bound,prev,found):
    if g+h(b)>bound: return g+h(b)
    if b==GOAL: found[0]=g; return FOUND
    z=b.index(0);best=INF
    for nb in NB[z]:
        if nb==prev: continue
        l=list(b);l[z],l[nb]=l[nb],l[z];t=tuple(l)
        r=search(t,g+1,bound,z,found)
        if r==FOUND: return FOUND
        if r<best: best=r
    return best
def solve(b):
    b=tuple(b)
    if b==GOAL: return 0
    found=[None];bound=h(b)
    while True:
        r=search(b,0,bound,-1,found)
        if r==FOUND: return found[0]
        if r==INF: return None
        bound=r
def main():
    d=sys.stdin.buffer.read().split()
    if not d: return
    T=int(d[0]);out=[]
    for i in range(T):
        out.append(str(solve(tuple(int(x) for x in d[1+i*16:1+i*16+16]))))
    sys.stdout.write("\n".join(out)+"\n")
if __name__=="__main__": main()
