import random
import matplotlib.pyplot as plt
import pandas as pd

processes = []
n = int(input("Enter number of processes: "))
for i in range(n):
    bt = random.randint(1, 10)
    processes.append({
        'PID': f'P{i+1}',
        'AT': random.randint(0, 10),
        'BT': bt,
        'RT': bt,  
        'Completed': False
    })

current_time = 0
completed_count = 0
timeline = [] 

def record_history(label, start, end):
    if not timeline:
        timeline.append((label, start, end))
        return
    last_lbl, last_start, last_end = timeline[-1]
    
    if last_lbl == label and last_end == start:
        timeline[-1] = (label, last_start, end)
    else:
        timeline.append((label, start, end))

while completed_count < n:
    available = [p for p in processes if p['AT'] <= current_time and not p['Completed']]

    if not available:
        record_history('Idle', current_time, current_time + 1)
        current_time += 1
        continue
    shortest_job = min(available, key=lambda x: (x['RT'], x['AT']))

    shortest_job['RT'] -= 1
    record_history(shortest_job['PID'], current_time, current_time + 1)
    current_time += 1

    if shortest_job['RT'] == 0:
        shortest_job['Completed'] = True
        completed_count += 1
        shortest_job['CT'] = current_time
        shortest_job['TAT'] = shortest_job['CT'] - shortest_job['AT']
        shortest_job['WT'] = shortest_job['TAT'] - shortest_job['BT']
        
        
df = pd.DataFrame(processes)
df = df[['PID', 'AT', 'BT', 'CT','WT','TAT']].sort_values(by='PID')

print("Preemptive SJF Results")
print(df.to_string(index=False))
print(f"average tat: {df['TAT'].mean()}")
print(f"average wt:  {df['WT'].mean()}")

fig, ax = plt.subplots(figsize=(10, 5))
up = df['PID'].unique()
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