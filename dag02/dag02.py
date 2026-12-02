# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()
p1='' 
p2='' 
f = open("input.txt", "r")
instr=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    instr.append(line)
    
f.close()
move={'U':(-1,0),'D':(1,0),'L':(0,-1),'R':(0,1)}
key1={(0,0):'1',(0,1):'2',(0,2):'3',(1,0):'4',(1,1):'5',(1,2):'6',(2,0):'7',(2,1):'8',(2,2):'9'}
key2={(0,2):'1',(1,1):'2',(1,2):'3',(1,3):'4',(2,0):'5',(2,1):'6',(2,2):'7',(2,3):'8',(2,4):'9',(3,1):'A',(3,2):'B',(3,3):'C',(4,2):'D'}
for line in instr:
    r1,c1=1,1
    r2,c2=2,0
    for s in line:
        if (r1+move[s][0],c1+move[s][1]) in key1:
            r1=r1+move[s][0]
            c1=c1+move[s][1]
        if (r2+move[s][0],c2+move[s][1]) in key2:
            r2=r2+move[s][0]
            c2=c2+move[s][1]            

    p1=p1+key1[(r1,c1)]
    p2=p2+key2[(r2,c2)]
    
    
        


print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))