# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import hashlib
start_time = time.time_ns()
p1=''
p2=0

inp='njfxhljp'

sr,sc=0,0
er,ec=3,3
ltr_open=['b','c','d','e','f']
dirs=[[-1,0],[1,0],[0,-1],[0,1]]
path_ltr=['U','D','L','R']
from collections import deque
stack=deque([[sr,sc,inp]])
while stack:
    r,c,path=stack.popleft()
    if r==3 and c==3:
        if p1=='':  
            p1=path[len(inp):]
        if len(path)>p2:
            p2=len(path)
        continue
    # Find open doors, first four letters of md5 of path
    md5_code=hashlib.md5(path.encode('utf-8')).hexdigest()[:4]
    for [dr,dc],ltr,path_s in zip(dirs,md5_code,path_ltr):
        if ltr not in ltr_open:
            continue
        if r+dr<0 or c+dc<0 or r+dr>3 or c+dc>3:
            continue
        stack.append([r+dr,c+dc,path+path_s])
        
            


print("Part 1",p1)
print("Part 2",p2-len(inp))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))