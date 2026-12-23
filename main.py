import re, glob
print(sum(map(int, re.findall(r'took=(\d+)ms', open(max(glob.glob('/input/*'))).read()))), file = open(max(glob.glob('/input/*')).replace('in','out'),'a'))
