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


def shortest_path(cur_node,visited,length,distances):
    if len(visited)==8:
        return length
    
    min_length=10**99
    for node in distances[cur_node]:
        if node in visited:
            continue
        new_visited=list(visited)
        new_visited.append(node)
        min_length=min(min_length,shortest_path(node,new_visited,length+distances[cur_node][node],distances))
    return min_length

def shortest_roundtrip(cur_node,visited,length,distances,end_node):
    if len(visited)==8:
        return length+distances[cur_node][end_node]
    
    min_length=10**99
    for node in distances[cur_node]:
        if node in visited:
            continue
        new_visited=list(visited)
        new_visited.append(node)
        min_length=min(min_length,shortest_roundtrip(node,new_visited,length+distances[cur_node][node],distances,end_node))
    return min_length
        

f = open("input.txt", "r")
numbs=dict()
grid=list()
for r,line in enumerate(f):
    line=line.replace('\n','')
    for c,s in enumerate(line):
        if s.isnumeric():
            numbs[s]=(r,c)
    grid.append(line)
    print(line)
f.close()

dirs=[[1,0],[-1,0],[0,1],[0,-1]]

maxr=r+1
maxc=c+1


distances=dict()
for n in numbs:
    min_dist=np.ones((maxr,maxc))*10**99
    sr,sc=numbs[n]
    
    stack = deque([[sr,sc,0]])
    while stack:
        r,c,steps=stack.popleft()
        
        for dr,dc in dirs:
            if grid[r+dr][c+dc]=='#':
                continue
            elif steps+1<min_dist[r+dr,c+dc]:
                min_dist[r+dr,c+dc]=steps+1
                stack.append([r+dr,c+dc,steps+1])
    distances[n]={}
    for m in numbs:
        if n==m:
            continue
        distances[n][m]=min_dist[numbs[m]]


print("Part 1",shortest_path('0',['0'],0,distances))
print("Part 1",shortest_roundtrip('0',['0'],0,distances,'0'))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))