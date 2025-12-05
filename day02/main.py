v1=lambda n:(s:=str(n))[0]>'0'and len(s)%2<1 and s[:len(s)//2]==s[len(s)//2:]
v2=lambda n:(s:=str(n))[0]>'0'and any(len(s)%d<1 and s[:d]*(len(s)//d)==s for d in range(1,len(s)//2+1))
s=lambda f,v:sum(n for r in open(f).read().strip().split(',')for a,b in[r.split('-')]for n in range(int(a),int(b)+1)if v(n))
print(s("sample.txt",v1),s("input.txt",v1),s("sample.txt",v2),s("input.txt",v2))
