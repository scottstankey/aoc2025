from functools import reduce as F
def s(f):
 P=open(f).read().strip().split('\n\n');R=[(int(a),int(b))for r in P[0].split('\n')for a,b in[r.split('-')]];M=F(lambda M,r:M[:-1]+[(M[-1][0],max(M[-1][1],r[1]))]if r[0]<=M[-1][1]+1 else M+[r],sorted(R)[1:],[sorted(R)[0]])
 return sum(any(a<=i<=b for a,b in R)for i in map(int,P[1].split('\n'))),sum(b-a+1 for a,b in M)
print(*s("sample.txt"),*s("input.txt"))
