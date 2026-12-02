# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

import re
p1=0
p2=0
triangles=list()

f = open("input.txt", "r")
a1,a2,b1,b2,c1,c2=0,0,0,0,0,0
for i,line in enumerate(f):
    [a,b,c]=[int(d) for d in re.findall(r'\d+',line)]
    if a+b>c and a+c>b and b+c>a:
        p1+=1
    if (i%3==0):
        a1,b1,c1=a,b,c
    elif (i%3==1):
        a2,b2,c2=a,b,c
    elif (i%3==2):
        triangles.extend([[a1,a2,a],[b1,b2,b],[c1,c2,c]])
    
f.close()

for a,b,c in triangles:
    if a+b>c and a+c>b and b+c>a:
        p2+=1    



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))