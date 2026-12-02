# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

def run_instructions(reg,cur_instr,instructions):
    while cur_instr<len(instructions):
        #print(cur_instr,instructions[cur_instr])       

        instruction=instructions[cur_instr]
        instr=instruction[0]
        values=instruction[1:]
        #print(values)
        value_1=reg[values[0]] if values[0].isalpha() else int(values[0])
        if len(values)==2:
            value_2=reg[values[1]] if values[1].isalpha() else int(values[1])

        if instr=='set': #set
            reg[values[0]]=value_2
        elif instr=='hlf': #half
            reg[values[0]]=value_1//2
        elif instr=='cpy': #copy 1 into 2
            reg[values[1]]=value_1
        elif instr=='tpl': #triple
            reg[values[0]]*=3
        elif instr=='inc': #increment
            reg[values[0]]+=1
        elif instr=='dec': #increment
            reg[values[0]]-=1
        elif instr=='jmp': #jump
            cur_instr+=value_1
            continue
        elif instr=='jie': #jump if even
            if value_1%2==0:
                cur_instr+=value_2
                continue
        elif instr=='jio': #Jump if one
            if value_1==1:
                cur_instr+=value_2
                continue            
        elif instr=='add': #add
            reg[values[0]]=reg[values[1]]+value_2   
        elif instr=='sub': #substract
            reg[values[0]]=reg[values[1]]-value_2
        elif instr=='mul': #multiply
            reg[values[0]]=reg[values[1]]*value_2
        elif instr=='mod': #modulo
            reg[values[0]]=reg[values[1]]%value_2
        elif instr=='jgz': #jump greater than zero
            if value_1>0:
                cur_instr+=value_2  
                continue
        elif instr=='jnz': #jump not zero
            if value_1!=0:
                cur_instr+=value_2
                continue
        cur_instr+=1    
    return reg['a']

instructions=list()
reg=dict()
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace('+','').replace(', ',' ').replace('\n','')
    data=line.split(' ')
    instructions.append(line.split(' '))
    if data[1].isnumeric():
        continue
    if data[1] in reg:
        continue
    else:
        reg[data[1]]=0 
f.close()
reg_start=dict(reg)
print("Part 1",run_instructions(reg,0,instructions))
reg=reg_start
reg['c']=1
print("Part 2",run_instructions(reg,0,instructions))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))