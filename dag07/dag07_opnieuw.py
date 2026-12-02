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

def find_all(string,substring):
    if substring not in string:
        return [-1]
    locations=list()
    index=0
    while index<len(string)-len(substring):
        if string[index:index+len(substring)]==substring:
            locations.append(index)
        index+=1
    
    return locations

def tls_abba(string):
    score=0
    for ind,[a,b,c,d] in enumerate(zip(string,string[1:],string[2:],string[3:])):
        if a!=b and a==d and b==c:
            if string[:ind].count('[')==string[:ind].count(']'):
                score=1
            else:
                return 0
    return score

def ssl_aba(string):
    find_bab=list()
    for index,[a,b,c] in enumerate(zip(string,string[1:],string[2:])):
        if a!=b and a==c and string[:index].count('[')==string[:index].count(']'):
            find_bab.append(b+a+b)

    for to_find in find_bab:
        if to_find in string:
            indices=find_all(string,to_find)
            for index in indices:
                if string[:index].count('[')==string[:index].count(']')+1:
                    return 1
                index=string.find(to_find,index)

    return 0
        

f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    p1+=tls_abba(line)
    p2+=ssl_aba(line)
    
f.close()



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))