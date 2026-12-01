import os,json,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL","http://127.0.0.1:8080")
def P(p,d=None):
    r=urllib.request.Request(U+p,data=json.dumps(d or {}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
def xy(i):
    r=i//4; return (i%4)*2+(r&1),r
def ij(f,r): return r*4+(f-(r&1))//2
def sq(i):
    f,r=xy(i); return chr(97+f)+str(r+1)
def gen(pos,side):
    d=1 if side=='b' else -1; me=side; mk=me.upper(); op='w' if side=='b' else 'b'; ok=op.upper(); far=7 if side=='b' else 0
    caps=[]
    def jump(i,pos,taken,path):
        f,r=xy(i); c=pos[i]; king=c==mk
        dirs=[(1,d),(-1,d)] if not king else [(1,d),(-1,d),(1,-d),(-1,-d)]
        ext=False
        for df,dr in dirs:
            jf,jr=f+df,r+dr; lf,lr=f+2*df,r+2*dr
            if 0<=jf<8 and 0<=jr<8 and 0<=lf<8 and 0<=lr<8:
                j=ij(jf,jr); l=ij(lf,lr)
                if pos[j] in (op,ok) and pos[l]=='.' and j not in taken:
                    ext=True
                    p=list(pos); p[i]='.'; p[j]='.'
                    nc=mk if (king or lr==far) else c
                    p[l]=nc
                    jump(l,''.join(p),taken|{j},path+[l])
        if not ext and len(path)>1: caps.append(path)
    for i,c in enumerate(pos):
        if c in (me,mk): jump(i,pos,set(),[i])
    if caps:
        return [(''.join(sq(x) for x in pa),apply(pos,pa)) for pa in caps]
    out=[]
    for i,c in enumerate(pos):
        if c not in (me,mk): continue
        f,r=xy(i); king=c==mk
        dirs=[(1,d),(-1,d)] if not king else [(1,d),(-1,d),(1,-d),(-1,-d)]
        for df,dr in dirs:
            if 0<=f+df<8 and 0<=r+dr<8:
                j=ij(f+df,r+dr)
                if pos[j]=='.':
                    p=list(pos); p[i]='.'; p[j]=mk if (king or r+d==far) else c
                    out.append((sq(i)+sq(j),''.join(p)))
    return out
def apply(pos,path):
    p=list(pos); c=p[path[0]]; p[path[0]]='.'
    for a,b in zip(path,path[1:]):
        fa,ra=xy(a); fb,rb=xy(b)
        if abs(fa-fb)==2: p[ij((fa+fb)//2,(ra+rb)//2)]='.'
        p[b]=c
    if c in 'bw' and xy(path[-1])[1]==(7 if c=='b' else 0): p[path[-1]]=c.upper()
    return ''.join(p)
TT={}; NODES=0; BUDGET=60000
def ev(pos,side):
    me=side; op='w' if side=='b' else 'b'; d=1 if side=='b' else -1
    s=0
    for i,c in enumerate(pos):
        if c==me: s+=100+(i//4 if d>0 else 7-i//4)
        elif c==me.upper(): s+=140
        elif c==op: s-=100+((7-i//4) if d>0 else i//4)
        elif c==op.upper(): s-=140
    return s
def neg(pos,side,depth,a,b):
    global NODES
    NODES+=1
    if NODES>BUDGET or depth==0: return ev(pos,side)
    op='w' if side=='b' else 'b'
    key=(pos,side)
    t=TT.get(key)
    if t and t[0]>=depth: return t[1]
    ms=gen(pos,side)
    if not ms: return -50000+depth
    best=-10**9
    for mv,np in ms:
        v=-neg(np,op,depth-1,-b,-a)
        if v>best: best=v
        if v>a: a=v
        if a>=b: break
    TT[key]=(depth,best)
    return best
def choose(g):
    pos=g.get("position") or g.get("board") or ""
    if not pos and isinstance(g,str):
        f=g.split(); pos=f[0] if f else ""
    if not isinstance(g,dict): return ""
    t=str(g.get("turn") or g.get("side") or "b")
    side='b' if t.lower().startswith('b') else 'w'
    legal=g.get("legal_moves") or g.get("moves") or []
    NODES=0; TT.clear()
    ms=gen(pos,side)
    if not ms: return legal[0] if legal else ""
    best=""; bv=-10**9; op='w' if side=='b' else 'b'
    for mv,np in ms:
        v=-neg(np,op,5,-10**9,10**9)
        if v>bv: bv=v; best=mv
    if best not in legal: best=legal[0]
    return best
def main():
    g=P("/game")
    while isinstance(g,dict) and g.get("status")=="your_move":
        mv=choose(g)
        g=P("/move",{"game":g.get("id",g.get("game",g)),"move":mv})

if __name__=="__main__": main()
