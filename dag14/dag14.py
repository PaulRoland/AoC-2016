# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import hashlib
start_time = time.time_ns()
p1=0
p2=0
inp='ahsbgdzn'
#inp='abc'

hash_list=list()

heplets={'0':[],'1':[],'2':[],'3':[],'4':[],'5':[],'6':[],'7':[],'8':[],'9':[],'a':[],'b':[],'c':[],'d':[],'e':[],'f':[]}
heplets_stretch={'0':[],'1':[],'2':[],'3':[],'4':[],'5':[],'6':[],'7':[],'8':[],'9':[],'a':[],'b':[],'c':[],'d':[],'e':[],'f':[]}

def stretch(code1):
    #hash 2016 times, geen idee waarom dat nodig of moeilijker is, maarja
    for _ in range(0,2016):
        code1=hashlib.md5(code1.encode('utf-8')).hexdigest()
    return code1
        

def has_heplet(string):
    hep_list=list()
    for a,b,c,d,e in zip(string,string[1:],string[2:],string[3:],string[4:]):
        if a==b and b==c and c==d and d==e:
            hep_list.append(a)    
    return list(set(hep_list))

def has_triplet(string):
    trip_list=list()
    for a,b,c in zip(string,string[1:],string[2:]):
        if a==b and b==c:
            trip_list.append(a) 
            break
    return trip_list
    


#Find heplets in the first 1000 keys
for index in range(0,1000):
    code=inp+str(index)
    md5_code=hashlib.md5(code.encode('utf-8')).hexdigest()
    hash_list.append(stretch(md5_code))
    for number in has_heplet(md5_code):
        heplets[number].append(index)
    for number in has_heplet(hash_list[-1]):
        heplets_stretch[number].append(index)            
            
keys=0
keys2=0
index=0
while keys<64 or keys2<64:
    #Generate the next heplet
    code1,code2=inp+str(index),inp+str(1000+index)
    md5_code1=hashlib.md5(code1.encode('utf-8')).hexdigest()
    md5_code2=hashlib.md5(code2.encode('utf-8')).hexdigest()
    
    for number in has_heplet(md5_code2):
        heplets[number].append(index+1000)
    hash_list.append(stretch(md5_code2))
    for number in has_heplet(hash_list[-1]):
        heplets_stretch[number].append(index+1000) 

    for triplet in has_triplet(md5_code1):
        #print(index,triplet)
        #print(heplets[triplet])
        for hep_ind in heplets[triplet]:
            if hep_ind>index+1 and hep_ind<=index+1000:
                keys+=1
                if keys==64:
                    p1=index
                break
            
    for triplet in has_triplet(hash_list[index]):
        for hep_ind in heplets_stretch[triplet]:
            if hep_ind>index+1 and hep_ind<=index+1000:
                keys2+=1
                if keys2==64:
                    p2=index
                break           
    index+=1




print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))