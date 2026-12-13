from glob import*;s,=glob('/input/*');a=open(s).read().split();w=open(f'/output/{s[7:-2]}out','w');i=1
while a[i:]:
 r,c=map(int,a[i:i+2]);W=c+1;b='#'*W;g=b+'#'.join(a[i+2:(i:=i+r+2)])+'#'+b;f=v={g.index('S')};e=g.index('E');d=0
 while f and e not in f:f={x+o for x in f for o in(1,-1,W,-W)if g[x+o]!='#'}-v;v|=f;d+=1
 print(d if f else-1,file=w)
