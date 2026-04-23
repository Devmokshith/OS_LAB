import random
import matplotlib.pyplot as plt
import pandas as pd

n = int(input("Enter number of processes: "))

process = []

for i in range(n):
    process.append({
        'PID': f'P{i+1}',
        'AT': random.randint(0, 10),
        'BT': random.randint(1, 10),
        'Priority': random.randint(1, 5),
        'cm':False
    })

ct = 0
tl = []
cmpc = 0

while cmpc < n:
    available = [p for p in process if p['AT'] <= ct and not p['cm']]

    if not available:
        nt = min(p['AT'] for p in process if not p['cm'])
        tl.append(('Idle', ct, nt))
        ct = nt
        continue

    p = min(available, key=lambda x: (x['Priority'], x['AT']))

    # s = ct
    # e = s + p['BT']

    # p['CT'] = e
    # p['TAT'] = e - p['AT']
    # p['WT'] = p['TAT'] - p['BT']

    # tl.append((p['PID'], s, e))
    # ct = e
    p['start'] = ct
    p['CT'] = p['start'] + p['BT']
    p['TAT'] = p['CT'] - p['AT']
    p['WT'] = p['TAT'] - p['BT']
    tl.append((p['PID'], p['start'], p['CT']))
    ct = p['CT']
    p['cm'] = True
    cmpc += 1

df = pd.DataFrame(process).sort_values(by='PID')

avg_wt = df['WT'].mean()
avg_tat = df['TAT'].mean()

print("Non Preemptive Priority")
print(df[['PID','AT','BT','Priority','CT','TAT','WT']].to_string(index=False))
print(f"\nAverage Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")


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