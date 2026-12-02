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

inp=3012210
elves=dict()
for i in range(0,inp):
    elves[i]=[1,(i+1)%inp]
   
new_i=0
while True:
    if elves[new_i][0]==0:
        new_i=(new_i+1)%inp
        continue
    #print(elves)
    
    elves[new_i][0]+=elves[elves[new_i][1]][0]
    elves[elves[new_i][1]][0]=0
    elves[new_i][1]=elves[elves[new_i][1]][1]
    
    if new_i==elves[new_i][1]:
        break
    new_i=elves[new_i][1]

print("Part 1",new_i+1)


elves=list(range(1,inp+1))
cur_i=0
removed=set()
remov_len=inp/2

count=0
while count<inp-1:
    i_remove=(cur_i+int(remov_len))%(inp-count)
    #print("Current",elves[cur_i],"to remove",elves[i_remove])
    if count%1000==0:
        print(count)

    del elves[i_remove]
    if i_remove<cur_i:
        cur_i-=1
    count+=1
    cur_i=(cur_i+1)%(inp-count)
    remov_len-=0.5
    


    



print("Part 2",elves[0])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))