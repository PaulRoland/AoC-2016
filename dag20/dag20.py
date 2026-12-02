# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

def merge_ranges(ranges):
    start_stop=list()
    for a,b in ranges:
        start_stop.append([a,1])
        start_stop.append([b,-1])
    start_stop.sort()

    n_starts=0
    merged_ranges=list()
    left=0
    for n,flag in start_stop:
        if n_starts==0:
            left=n
        n_starts+=flag
        
        if n_starts==0:
            if len(merged_ranges)==0:
                merged_ranges.append([left,n])

            elif left==merged_ranges[-1][1]+1:
                merged_ranges[-1][1]=n 
            else:
                merged_ranges.append([left,n])

    return merged_ranges
    

f = open("input.txt", "r")
ranges=list()
for i,line in enumerate(f): 
    ranges.append([int(d) for d in line.split('-')])
f.close()

new_ranges=merge_ranges(ranges)

blocked=0
for l,r in new_ranges:
    blocked+=(r-l)+1
    
allowed=4294967296-blocked

print("Part 1",new_ranges[0][1]+1)
print("Part 2",allowed)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))