# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

from collections import deque
p1=0
p2=0
bots=dict()
bot_values=dict()
start_bot=0
f = open("input.txt", "r")
for i,line in enumerate(f):
    data=line.replace('\n','').replace('bot ','bot').replace('output ','output').split(' ')
    if len(data)>5:
        #[bot_id,low_d,high_id]=data[0],data[4],data[8]
        bots[data[0]]=[data[4],data[8]]
    else:
        bot_id=data[4]
        value=data[1]
        if bot_id in bot_values:
            bot_values[bot_id].append(int(value))
            start_bot=bot_id
        else:
            bot_values[bot_id]=[int(value)]
f.close()

bots_to_process=deque([start_bot])
while bots_to_process:
    bot_id=bots_to_process.popleft()
    [a,b]=bot_values[bot_id]
    del bot_values[bot_id]
    bot_1,bot_2=bots[bot_id]
    
    if (a==17 and b==61) or (a==61 and b==17):
        p1=bot_id
    
    if bot_1 in bot_values:
        bot_values[bot_1].append(min(a,b))
        bots_to_process.append(bot_1)
    else:
        bot_values[bot_1]=[min(a,b)]
        
    if bot_2 in bot_values:
        bot_values[bot_2].append(max(a,b))
        bots_to_process.append(bot_2)
    else:
        bot_values[bot_2]=[max(a,b)]   

print("Part 1",int(p1[3:]))
print("Part 2",bot_values['output0'][0]*bot_values['output1'][0]*bot_values['output2'][0])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))