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

def run_instructions(reg,cur_instr,instructions):
    d_prev=-1000000
    count=0
    while cur_instr<len(instructions):
        #print(cur_instr,instructions[cur_instr])       
        if reg['d'] > d_prev:
            d_prev=reg['d']
            #print(count,reg)
        instruction=instructions[cur_instr]
        instr=instruction[0]
        values=instruction[1:-1]
        toggled=instruction[-1]
        
        if toggled==True:
            count+=1
            #print("toggled!")
            #print(reg)
            if len(values)==1:
                if instr=='inc':
                    instr='dec'
                else:
                    instr='inc'
            if len(values)==2:
                if instr=='jnz':
                    instr='cpy'
                else:
                    instr='jnz'
                
        value_1=reg[values[0]] if values[0].isalpha() else int(values[0])
        if len(values)==2:
            value_2=reg[values[1]] if values[1].isalpha() else int(values[1])

        if instr=='set': #set
            reg[values[0]]=value_2
        elif instr=='tgl':
            if cur_instr+value_1<len(instructions):
                instructions[cur_instr+value_1][-1]^=1 #toggle true/false

        elif instr=='hlf': #half
            reg[values[0]]=value_1//2
        elif instr=='cpy': #copy 1 into 2
            reg[values[1]]=value_1
        elif instr=='tpl': #triple
            reg[values[0]]*=3
        elif instr=='inc': #increment
            reg[values[0]]+=1
            #print(reg)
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
            #print(reg,cur_instr)
            #print(count,reg)
            if value_1>0:
                cur_instr+=value_2  
                continue
        elif instr=='jnz': #jump not zero
            #print(count,reg,values[0])
            if value_1!=0:
                cur_instr+=value_2
                continue
        cur_instr+=1
        #print(reg)
    return reg['a']

f = open("input.txt", "r")
instructions=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    new_instr=line.split(' ')
    new_instr.append(False)
    instructions.append(new_instr)
f.close()


reg={'a':7,'b':0,'c':0,'d':0,'e':0}

reg_start=dict(reg)
p1=run_instructions(reg,0,instructions)
print("Part 1",p1)
#2 uur kijken naar getallen
#Veranderingen in D gevolgd en gekeken naar de output a
#Het is steeds een factorial van je input a met een bepaalde offset
offset = p1-(7*6*5*4*3*2*1)
print("Part 2",(12*11*10*9*8*7*6*5*4*3*2*1)+offset)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))