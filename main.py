import os,re
n,=os.listdir(d:='/input/');open(f'/output/{n[:-2]}out','w').write(f'{sum(map(int,re.findall(r'took=(\d{1,30})ms',open(d+n).read())))}')