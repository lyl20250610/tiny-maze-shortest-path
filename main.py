import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');T=os.listdir(i)[0];y=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+T[:-2]+'out','w');x=open(i+'/'+T).read().split()[1:]
while x:
 _=int(x[0]);w=int(x[1])+1;h='#'.join(x[2:2+_]);x=x[2+_:];o={h.index('S')};e=h.index('E');v=o;d=0
 while e not in o and o:
  o={n for a in o for n in(a-1,a+1,a-w,a+w)if -1<n<len(h)and h[n]!='#'}-v;v|=o;d+=1
 print(d if e in o else-1,file=y)