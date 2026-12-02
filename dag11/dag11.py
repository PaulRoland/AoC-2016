# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

from collections import deque
from itertools import combinations
import time


def check_floors(floors,objects):
    for floor_n,floor in enumerate(floors):
        chips_without=False
        other_gens=False
        for gen,chip in zip(objects[::2],objects[1::2]): #objects is gesoreerd, zoek naar materiaal-generator en materiaal-micrchip
            if chip in floor and gen not in floor:
                chips_without=True
            if gen in floor:
                other_gens=True
                
            if chips_without==True and other_gens==True:
                return False
    return True
    
def copy_floor(floors):
    new=list()
    for floor in floors:
        floor_info=list()
        for element in floor:
            floor_info.append(element)
        new.append(floor_info)
    return new

def get_status(cur_floor,floors,objects):
    #pairs,generators,chips,cur_floor
    status=[0,0,0,0,0,0,0,0,0,cur_floor]
    for ind,floor in enumerate(floors):
        for gen,chip in zip(objects[::2],objects[1::2]):
            if chip in floor and gen in floor:
                status[ind]+=1
                
        for string in floor:
            if 'micro' in floor:
                status[ind+3]+=1
            else:
                status[ind+6]+=1
    return tuple(status)
   

start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
floors=list()

for i,line in enumerate(f):
    line=line.replace(' generator','-generator').replace('-compatible microchip','-microchip').replace('and a','a').replace('\n','').replace('.','').replace(',','')
    if 'relevant' in line:
        floors.append([])
        break
    floors.append(line.split(' ')[5::2])
f.close()


def solve_puzzle(floors,cur_floor):
    objects=list()
    for floor in floors:
        for obj in floor:
            objects.append(obj)
    objects.sort()
      
    status_evaluated=set()
    stack=deque([[floors,cur_floor,0]])
    #Stack met actief voorkomen van bewandelde/bekende situaties
    while stack:
        floors,cur_floor,steps=stack.popleft()
        if len(floors[0])+len(floors[1])+len(floors[2])==0:
            return steps
    
        #Nieuwe paden
        if len(floors[cur_floor])>1:
            #Combinations of two
            for a,b in combinations(floors[cur_floor],2):
                #Ga nooit met twee dingen naar beneden, blijkt te werken....
                #if cur_floor>0:
                #    new_floors=copy_floor(floors)
                #    new_floors[cur_floor].remove(a)
                #    new_floors[cur_floor].remove(b)
                #    new_floors[cur_floor-1].append(a)
                #    new_floors[cur_floor-1].append(b)
                #    status = get_status(cur_floor-1,new_floors,objects)
                #    if status not in status_evaluated and check_floors(new_floors,objects):
                #        status_evaluated.add(status)
                #        stack.append([new_floors,cur_floor-1,steps+1])
                        
                if cur_floor<3:
                    new_floors=copy_floor(floors)
                    new_floors[cur_floor].remove(a)
                    new_floors[cur_floor].remove(b)
                    new_floors[cur_floor+1].append(a)
                    new_floors[cur_floor+1].append(b)
                    status = get_status(cur_floor+1,new_floors,objects)
                    if status not in status_evaluated and check_floors(new_floors,objects):
                        status_evaluated.add(status)
                        stack.append([new_floors,cur_floor+1,steps+1])   
        #Move a single
        for a in floors[cur_floor]:
            if cur_floor>0:
                new_floors=copy_floor(floors)
                new_floors[cur_floor].remove(a)
                new_floors[cur_floor-1].append(a)
                status = get_status(cur_floor-1,new_floors,objects)
                if status not in status_evaluated and check_floors(new_floors,objects):
                        status_evaluated.add(status)
                        stack.append([new_floors,cur_floor-1,steps+1])
                
            if cur_floor<3:
                new_floors=copy_floor(floors)
                new_floors[cur_floor].remove(a)
                new_floors[cur_floor+1].append(a)
                status = get_status(cur_floor+1,new_floors,objects)
                if status not in status_evaluated and check_floors(new_floors,objects):
                    status_evaluated.add(status)
                    stack.append([new_floors,cur_floor+1,steps+1])         
 
print("Part 1",solve_puzzle(floors,0))
floors[0].extend(['elerium-generator','elerium-microchip','dilithium-generator','dilithium-microchip'])
print("Part 2",solve_puzzle(floors,0))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))