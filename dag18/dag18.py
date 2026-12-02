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
traps=set()
f = open("input.txt", "r")
for i,line in enumerate(f):
    for n,s in enumerate(line):
        if s=='^':
            traps.add(n)
f.close()
length=n+1

iterations=400000
safe_tiles=length-len(traps)

for it in range(0,iterations-1):

    new_traps=set()
    for n in range(0,length):
        #Condensed rules 110, 011, 100 ,001 => 011 001:0x1  and 110 100:1x0
        if n-1 in traps and n+1 not in traps:
            new_traps.add(n)
        elif n+1 in traps and n-1 not in traps:
            new_traps.add(n)

    traps=set(new_traps)
    safe_tiles+=length-len(new_traps)
    if it==38:
        p1=safe_tiles
        print(p1)

            
        
    


print("Part 1",p1)
print("Part 2",safe_tiles)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))