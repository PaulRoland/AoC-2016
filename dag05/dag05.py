# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import hashlib
start_time = time.time_ns()
p1='' 
p2=0

basecode='ojvtpuvg'
password=['']*8
n=0
while True: 
    code=basecode+str(n)
    md5_code=hashlib.md5(code.encode('utf-8')).hexdigest()
    n+=1
    if md5_code[:5]=='00000':

        p1+=md5_code[5]
        if md5_code[5].isalpha():
            continue
        hexd=int(md5_code[5])
        if int(hexd)>7:continue
        if password[hexd]=='':
            password[hexd]=md5_code[6]
        
        if '' not in password:
            break

print("Part 1",p1[:8])
print("Part 2",''.join(password))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))