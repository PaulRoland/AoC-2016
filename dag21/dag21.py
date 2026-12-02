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
f = open("input.txt", "r")
scramble=list('abcdefgh')
instr=list()
scrambles=list()
for ii,line in enumerate(f):
    inp=''.join(scramble)
    line=line.replace('left ','-').replace('right ','').replace('','').replace('\n','')
    instr.append(line)
    if 'rotate' in line:
        if 'based' in line:
            ltr=line[-1]
            ind=scramble.index(ltr)
            if ind>=4:
                n=2+ind
            else:
                n=1+ind
        else:
            n=int(line.split(' ')[1])
        n=n%len(scramble)
        scramble=scramble[-n:]+scramble[:-n]

    elif 'reverse' in line:
        n1=int(line.split(' ')[-3])
        n2=int(line.split(' ')[-1])
        scramble=scramble[:n1]+scramble[n1:n2+1][::-1]+scramble[n2+1:]

    elif 'move' in line:
        n1=int(line.split(' ')[-4])
        n2=int(line.split(' ')[-1])
        #print("move",n1,n2)
        ltr=scramble[n1]
        scramble=scramble[:n1]+scramble[n1+1:]
        scramble=scramble[:n2]+list(ltr)+scramble[n2:]
        
    elif 'swap' in line and 'letter' in line:
        ltr1=line.split(' ')[-1]
        ltr2=line.split(' ')[-4]
        for i,s in enumerate(scramble):
            if s==ltr1:
                scramble[i]=ltr2
            elif s==ltr2:
                scramble[i]=ltr1
        scramble=list(scramble)
                
    elif 'swap' in line:
        n1=int(line.split(' ')[-4])
        n2=int(line.split(' ')[-1])
        ltr=scramble[n1]
        scramble[n1]=scramble[n2]
        scramble[n2]=ltr

    scrambles.append([inp,line,''.join(scramble)])
f.close()
print("Part 1",''.join(scramble))


unscramble=list('fbgdceah')
for was,line,became in scrambles[::-1]:
    if 'rotate' in line:
        if 'based' in line:
            for n_test in range(0,len(unscramble)):
                test=unscramble[-n_test:]+unscramble[:-n_test]
                ltr=line[-1]
                ind=test.index(ltr)
                if ind>=4:
                    n=2+ind
                else:
                    n=1+ind
                if -n_test%len(unscramble)==n%len(unscramble):
                    unscramble=test
                    break
        else:
            n=int(line.split(' ')[1])
            n=(-n)%len(unscramble)
            unscramble=unscramble[-n:]+unscramble[:-n]

    elif 'reverse' in line:
        n1=int(line.split(' ')[-3])
        n2=int(line.split(' ')[-1])
        unscramble=unscramble[:n1]+unscramble[n1:n2+1][::-1]+unscramble[n2+1:]

    elif 'move' in line:
        n1=int(line.split(' ')[-4])
        n2=int(line.split(' ')[-1])
        #print("move",n1,n2)
        ltr=unscramble[n2]
        unscramble=unscramble[:n2]+unscramble[n2+1:]
        unscramble=unscramble[:n1]+list(ltr)+unscramble[n1:]
        
    elif 'swap' in line and 'letter' in line:
        ltr1=line.split(' ')[-1]
        ltr2=line.split(' ')[-4]
        for i,s in enumerate(unscramble):
            if s==ltr1:
                unscramble[i]=ltr2
            elif s==ltr2:
                unscramble[i]=ltr1

    elif 'swap' in line:
        n1=int(line.split(' ')[-4])
        n2=int(line.split(' ')[-1])
        ltr=unscramble[n1]
        unscramble[n1]=unscramble[n2]
        unscramble[n2]=ltr


print("Part 2",''.join(unscramble))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))