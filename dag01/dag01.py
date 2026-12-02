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
    data=line.split(', ')
    
f.close()

dirs=((-1,0),(0,1),(1,0),(0,-1))

cur_dir,r,c=0,0,0
for dl in data:
    dr=dl[0]
    length=int(dl[1:])
    
    cur_dir=(cur_dir+(dr=='R')-(dr=='L'))%4
    r+=dirs[cur_dir][0]*length
    c+=dirs[cur_dir][1]*length
print("Part 1",abs(r)+abs(c))

cur_dir,r,c=0,0,0
visited={(0,0)}
for dl in data:
    stop=False
    dr=dl[0]
    length=int(dl[1:])
    
    cur_dir=(cur_dir+(dr=='R')-(dr=='L'))%4
    for n in range(1,length+1):
        r+=dirs[cur_dir][0]
        c+=dirs[cur_dir][1] 
        if (r,c) in visited:
            stop=True
            break
        visited.add((r,c))
    if stop==True:
        break

print("Part 2",abs(r)+abs(c))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))