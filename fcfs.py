import random 
import pandas as pd
import matplotlib.pyplot as plt

n = int(input("No of Process: "))
process = []
for i in range(n):
    process.append({
        'PID' : f"P{i+1}",
        'AT' : random.randint(0,10),
        'BT' : random.randint(1, 10)
    })

process.sort(key = lambda x:x['AT'])
ct = 0
tl = []

for p in process:
    if ct < p['AT']:
        tl.append(("Idle", ct, p['AT']))
        ct = p['AT']
    p['start'] = ct
    p['CT'] = p['start'] + p['BT']
    p['TAT'] = p['CT'] - p['AT']
    p['WT'] = p['TAT'] - p['BT']
    tl.append((p['PID'], p['start'], p['CT']))
    ct = p['CT']

print("cpu scheduling FCFS")
df = pd.DataFrame(process).sort_values(by='PID')
print(df.to_string(index=False))
print(f"average tat: {df['TAT'].mean()}")
print(f"average wt:  {df['WT'].mean()}")

fig, ax = plt.subplots(figsize=(10, 5))
up = df['PID'].unique()
yp = {pid : i for i, pid in enumerate(up)}

for l, s, e in tl:
    d = e-s
    if l == 'Idle':
        ax.broken_barh([(s, d)], (-0.5, len(up)), color='tab:red')
    else:
        y = yp[l]
        ax.broken_barh([(s, d)], (y-0.5, 0.8))

ax.set_yticks(range(len(up)))
ax.set_yticklabels(yp.keys())
plt.show()