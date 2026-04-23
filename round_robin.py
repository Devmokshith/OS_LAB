import random
import pandas as pd
import matplotlib.pyplot as plt
from collections import deque

n = int(input("Enter number of processes: "))
tq = int(input("Enter Time Quantum: "))

processes = []
for i in range(n):
    bt = random.randint(1, 10)
    processes.append({
        'pid': f'P{i+1}',
        'at': random.randint(0, 10),
        'bt': bt,
        'rbt': bt
    })
    
processes.sort(key=lambda x: x['at'])

time = 0
queue = deque()
timeline = []
i = 0

if processes[0]['at'] > time:
    timeline.append(('Idle', time, processes[0]['at']))
    time = processes[0]['at']

queue.append(processes[0])
i = 1

completed = []

while queue or i < n:
    
    while i < n and processes[i]['at'] <= time:
        queue.append(processes[i])
        i += 1

    if not queue:
        next_time = processes[i]['at']
        timeline.append(('Idle', time, next_time))
        time = next_time
        continue

    p = queue.popleft()
    exec_time = min(tq, p['rbt'])

    start = time
    time += exec_time
    p['rbt'] -= exec_time

    timeline.append((p['pid'], start, time))

    while i < n and processes[i]['at'] <= time:
        queue.append(processes[i])
        i += 1

    if p['rbt'] > 0:
        queue.append(p)
    else:
        p['ct'] = time
        p['tat'] = p['ct'] - p['at']
        p['wt'] = p['tat'] - p['bt']
        completed.append(p)


df = pd.DataFrame(processes).sort_values(by='pid')

avg_tat = df['tat'].mean()
avg_wt = df['wt'].mean()
print(df.to_string(index=False))
print(f"\nAverage WT: {avg_wt:.2f}")
print(f"Average TAT: {avg_tat:.2f}")


fig, ax = plt.subplots(figsize=(10, 5))
up = df['pid'].unique()
yp = {pid : i for i, pid in enumerate(up)}

for l, s, e in timeline:
    d = e-s
    if l == 'Idle':
        ax.broken_barh([(s, d)], (-0.5, len(up)), color='tab:red')
    else:
        y = yp[l]
        ax.broken_barh([(s, d)], (y-0.5, 0.8))

ax.set_yticks(range(len(up)))
ax.set_yticklabels(yp.keys())
plt.show()