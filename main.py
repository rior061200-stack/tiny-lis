import os,bisect as b
A=os.getenv('MAKEFUN_INPUT_DIR','/input')
n=os.listdir(A)[0]
i=map(int,open(A+'/'+n).read().split())
w=open(f'{A[:-5]}output/{n[:-2]}out','w').write
for _ in' '*next(i):
 d=[]
 for _ in' '*next(i):
  j=b.bisect_left(d,x:=next(i));d[j:j+1]=[x]
 w(f'{len(d)}\n')