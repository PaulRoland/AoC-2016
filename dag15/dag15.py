# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import re
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
discs=list()
for i,line in enumerate(f):
    discs.append([int(d) for d in re.findall('\d+',line)])
f.close()

tim=0
while True:
    valid=True
    for n_disc,n_pos,_,start_pos in discs:
        if (start_pos+tim+n_disc)%n_pos!=0:
            valid=False
    if valid==True:
        p1=tim
        break
    tim+=1


discs.append([7,11,0,0])
tim=0
while True:
    valid=True
    for n_disc,n_pos,_,start_pos in discs:
        if (start_pos+tim+n_disc)%n_pos!=0:
            valid=False
    if valid==True:
        p2=tim
        break
    tim+=1

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))