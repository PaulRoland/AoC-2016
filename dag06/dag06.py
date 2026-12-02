# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

f = open("input.txt", "r")

def most_common(string):
    appearance=dict()
    for s in string:
        if s in appearance:
            appearance[s]+=1
        else:
            appearance[s]=1
    max_n=0
    max_s=''
    min_n=10**99
    min_s=''
    for s in appearance:
        if appearance[s]>max_n:
            max_s=s
            max_n=appearance[s]
        if appearance[s]<min_n:
            min_s=s
            min_n=appearance[s]
    return max_s,min_s


messages=''
for i,line in enumerate(f):
    line=line.replace('\n','')
    messages+=line
    
f.close()
p1,p2='',''
for a in range(0,len(line)):
    max_s,min_s=most_common(messages[a::len(line)])
    p1+=max_s
    p2+=min_s
    

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))