import glob,re
open(glob.glob('/input/*')[0].replace('in','out'),'w').write(str(sum(map(int, re.findall(r'took=(\d+)ms',open(glob.glob('/input/*')[0]).read())))))