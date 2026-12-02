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

string='00111101111101000'
length=272

while len(string)<length:  
    a=string
    b=a[::-1].replace('0','x').replace('1','0').replace('x','1')
    string=a+'0'+b

new_checksum=string[:length]
while len(new_checksum)%2==0:
    string=new_checksum
    new_checksum=''
    for l1,l2 in zip(string[::2],string[1::2]):
        if l1==l2:
            new_checksum+='1'
        else:
            new_checksum+='0'
    print(len(new_checksum))
p1=new_checksum
    
string='00111101111101000'
length=35651584

while len(string)<length:  
    a=string
    b=a[::-1].replace('0','x').replace('1','0').replace('x','1')
    string=a+'0'+b

new_checksum=string[:length]
while len(new_checksum)%2==0:
    string=new_checksum
    new_checksum=''
    for l1,l2 in zip(string[::2],string[1::2]):
        if l1==l2:
            new_checksum+='1'
        else:
            new_checksum+='0'
    print(len(new_checksum))
p2=new_checksum
    



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))