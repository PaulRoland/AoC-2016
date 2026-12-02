# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import numpy as np
import re
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
nc=50
nr=6
screen = np.zeros((nr,nc),np.uint8)


def draw_screen(screen):
    for row in screen:
        string=''
        for s in row:
            if s==1:
                string+='#'
            else:
                string+=' '
        print(string)
    print()
for i,line in enumerate(f):
    line=line.replace('\n','')
    nums=[int(d) for d in re.findall('\d+',line)]
    if 'rect' in line:
        screen[:nums[1],:nums[0]]=1
    elif 'rotate row' in line:
        row,n=nums
        screen[row,:]=np.concatenate((screen[row,nc-n:],screen[row,:nc-n]))
    elif 'rotate col' in line:
        col,n=nums
        screen[:,col]=np.concatenate((screen[nr-n:,col],screen[:nr-n,col]))
    
    draw_screen(screen)
f.close()



print("Part 1",np.sum(screen))
print("Part 2")
draw_screen(screen)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))