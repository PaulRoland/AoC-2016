# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import numpy as np
start_time = time.time_ns()
p1=0
p2=0


def open_wall(y,x,favorite_number): #row,col
    value=x*x + 3*x + 2*x*y + y + y*y + favorite_number
    bvalue=bin(value)[2:]
    number_of_ones=bvalue.count('1')
    #If number of ones == even, return 0, open
    #If number of ones == odd, return 1, closed
    return number_of_ones%2
    
inp=1364
favorite_number=inp
reach_c,reach_r=[31,39]
sr,sc=1,1

min_m=np.ones((1000,1000))*1000000000
from collections import deque
stack=deque([[sr,sc,0]])
dirs=[[1,0],[-1,0],[0,1],[0,-1]]

while stack:
    r,c,steps=stack.popleft()
    if r==reach_r and c==reach_c:
        p1=steps
        break
    for dr,dc in dirs:
        if r+dr<0 or c+dc<0:
            continue
        if open_wall(r+dr,c+dc,favorite_number)==0:
            if steps+1<min_m[r+dr,c+dc]:
                stack.append([r+dr,c+dc,steps+1])
                min_m[r+dr,c+dc]=steps+1

print("Part 1",p1)
print("Part 2",np.sum(min_m<=50))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))