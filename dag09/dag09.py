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
for i,line in enumerate(f):
    line=line.replace('\n','')
f.close()

def decompress1(string):
    cursor=0
    value=0
    while cursor<len(string):
        #vind volgend (axb)
        m=re.search(r'\(\d+x\d+\)',string[cursor:])
        if m:

            [n_s,n_t]=[int(d) for d in m.group(0)[1:-1].split('x')]
            value+=m.start(0)
            value+=n_t*n_s
            cursor+=m.end(0)+n_s
        else:
            value+=len(string)-cursor
            break
    return value

def decompress2(string):
    cursor=0
    value=0
    while cursor<len(string):
        m=re.search(r'\(\d+x\d+\)',string[cursor:])
        if m:
            [n_s,n_t]=[int(d) for d in m.group(0)[1:-1].split('x')]
            value+=m.start(0)
            #Expand de expand
            value+=n_t*decompress2(string[cursor+m.end(0):cursor+m.end(0)+n_s])
            cursor+=m.end(0)+n_s
        else:
            value+=len(string)-cursor
            break
    return value

p1=decompress1(line)
p2=decompress2(line)

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))