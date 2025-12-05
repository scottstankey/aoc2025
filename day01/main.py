from functools import reduce;s=lambda f:reduce(lambda a,m:((p:=(a[0]+(d:='RL'.index(m[0])*2-1)*(n:=int(m[1:])))%100),a[1]+(p==0),a[2]+max(0,(n-((-d*a[0])%100 or 100))//100+1)),open(f).read().split(),(50,0,0))[1:]
print(s("sample.txt"),s("input.txt"))
