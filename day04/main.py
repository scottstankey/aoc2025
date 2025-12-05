def s(f):
 D=[(a,b)for a in(-1,0,1)for b in(-1,0,1)if a|b];G=open(f).read().split();S={(r,c)for r,w in enumerate(G)for c,h in enumerate(w)if h=='@'};n=len(S);a=lambda q:sum((q[0]+d,q[1]+e)in S for d,e in D);p1=sum(a(q)<4 for q in S)
 while(A:={q for q in S if a(q)<4}):S-=A
 return p1,n-len(S)
print(*s("sample.txt"),*s("input.txt"))
