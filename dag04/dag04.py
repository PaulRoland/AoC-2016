# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()
p1=0
p2=0

f = open("input.txt", "r")
for i,line in enumerate(f):

    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')

    checksum=line[-6:-1]
    code=line[:-11].replace('-','')
    ID=int(line[-10:-7])
  
    check_count=list()
    for s in set(list(code)):
        check_count.append([code.count(s),1000-ord(s),s])
    check_count.sort(reverse=True)
    
    valid=True
    for a,b in zip(checksum,check_count):
        if a!=b[2]:
            valid=False
            break
    p1+=valid*ID
    
    p2_string=''
    offset=ord('a')
    for s in code:
        p2_string+=chr(offset+(ord(s)-offset+ID)%26)
    if 'north'in p2_string:
        p2=ID
        

    
    
    
f.close()



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))