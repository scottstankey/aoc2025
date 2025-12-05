from functools import reduce as R;s=lambda f,k:sum(int(R(lambda a,r:((m:=max(range(a[0],len(L)-r+1),key=lambda i:L[i]))+1,a[1]+L[m]),range(k,0,-1),(0,''))[1])for L in open(f).read().split())
print(s("sample.txt",2),s("input.txt",2),s("sample.txt",12),s("input.txt",12))
