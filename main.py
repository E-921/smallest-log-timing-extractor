import os
import re
print(sum(map(int, re.findall(r'took=(\d+)ms', open(next(os.scandir('/input')).path).read()))), file = open(next(os.scandir('/input')).path.replace('in','out'),'at'))