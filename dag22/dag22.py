# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import numpy as np
from collections import deque
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
data=dict()

tr,tc=29,35
#tr,tc=3,3
available=np.zeros((tr,tc))
sizes=np.zeros((tr,tc))
useds=np.zeros((tr,tc))
for i,line in enumerate(f):
    line=line.replace('\n','').replace('  ',' ').replace('  ',' ').replace('  ',' ')
    if i<2:
        continue
    [name,size,used,avail,usage]=line.split(' ')
    c,r=[int(d) for d in name.split('x')[1].split('-y')]
    #print(r,c)
    data[(r,c)]=[int(size[:-1]),int(used[:-1]),int(avail[:-1])]
    available[r,c]=int(avail[:-1])
    useds[r,c]=int(used[:-1])
    sizes[r,c]=int(size[:-1])
f.close()

for key1 in data:
    for key2 in data:
        if key1==key2:
            continue
        if data[key1][1]==0:
            continue
        if data[key1][1]<=data[key2][2]:
            p1+=1


dirs=[[-1,0],[1,0],[0,-1],[0,1]]
used=useds
gr=0
gc=tc-1
#try to move the goal data to the left
stepsm=0
while gc!=0:
    open_r=0
    open_c=gc-1
    
    if available[open_r,open_c]>used[gr,gc]:
        available[open_r,open_c]-=used[gr,gc]
        available[gr,gc]+=used[gr,gc]
        used[open_r,open_c]+=used[gr,gc]
        used[gr,gc]=0
        gc-=1
        p2+=1


    stack=deque([[open_r,open_c,0]])
    visited=set()
    visited.add((open_r,open_c,0))
    stepsm=0
    #Zoek steeds een steentje om door te schuiven
    #Beetje ineffecient want als er 10 moeten schuiven om het mogelijk te maken dan ga je er 10x doorheen
    #maargoed het werkt
    while stack:
        r,c,steps=stack.popleft()

        #Niet het belangrijke blok groter maken
        if r==gr and c==gc:
            continue

        for dr,dc in dirs:
            
            if (r+dr,c+dc) not in data:
                continue
            if r+dr==gr and c+dc==gc:
                continue
            
            value=used[r,c]
            if available[r+dr,c+dc]>=value:
                available[r+dr,c+dc]-=value
                available[r,c]+=value
                used[r+dr,c+dc]+=value
                used[r,c]=0
                stack=[]
                p2+=1
                break
            
            #Als hij theoretisch kan passen dan kijken of we dit volgende vakje kunnen leegmaken
            elif available[r+dr,c+dc]+used[r+dr,c+dc]>value and (r+dr,c+dc) not in visited:
                visited.add((r+dr,c+dc))
                stack.append([r+dr,c+dc,steps+1])

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))