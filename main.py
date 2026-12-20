import re, glob
print(sum(map(int, re.findall(r'took=(\d+)ms', open(glob.glob('/input/*')[0]).read()))), file=open(glob.glob('/input/*')[0].replace('in','out'),'w'))
