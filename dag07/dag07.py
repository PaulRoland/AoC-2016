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

def tls_abba(string):
    in_bracket=0
    abba_found=0
    for [s1,s2,s3,s4] in zip(string,string[1:],string[2:],string[3:]):
        in_bracket+=(s1=='[')-(s1==']')
        if s1==s4 and s2==s3 and s1!=s2:
            if in_bracket==0:
                abba_found = 1
                continue
            return 0
    return abba_found

def ssl_aba(string):
    in_bracket=0
    aba_found=list() #out of brackets
    bab_found=list() #in brackets
    for [s1,s2,s3] in zip(string,string[1:],string[2:]):
        in_bracket+=(s1=='[')-(s1==']')
        if s1==s3 and s1!=s2:
            if in_bracket==0:
                aba_found.append(s1+s2+s3)
            else:
                bab_found.append(s1+s2+s3)
    
    for aba in aba_found:
        for bab in bab_found:
            if aba[0]==bab[1] and aba[1]==bab[0]:
                return 1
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