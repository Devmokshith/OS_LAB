import random
import pandas as pd
import matplotlib.pyplot as plt

n = int(input("Enter number of processes: "))

processes = []
for i in range(n):
    bt = random.randint(1,10)
    processes.append({
        'PID': f'P{i+1}',
        'AT': random.randint(0, 10),
        'BT': bt,
        'RBT': bt,
        'Priority': random.randint(1, 5),
    })


ct = 0
cmpc = 0
tl = []

def hp(l, s, e):
    if not tl:
        tl.append((l, s, e))
        return
    lsl, lss, lse = tl[-1]

    if lsl == l and lse == s:
        tl[-1] = (l, lss, e)
    else:
        tl.append((l, s, e))


while cmpc < n:
    available = [p for p in processes if p['AT'] <= ct and p['RBT'] > 0]

    if not available:
        hp('Idle', ct, ct+1)
        ct += 1
        continue

    cur = min(available, key=lambda x: (x['Priority'], x['AT']))

    hp(cur['PID'], ct, ct+1)

    cur['RBT'] -= 1
    ct += 1

    if cur['RBT'] == 0:
        cur['CT'] = ct
        cur['TAT'] = cur['CT'] - cur['AT']
        cur['WT'] = cur['TAT'] - cur['BT']
        cmpc += 1

df = pd.DataFrame(processes).sort_values(by='PID')

avg_wt = df['WT'].mean()
avg_tat = df['TAT'].mean()

print("\nPreemptive Priority Scheduler Results")
print(df.to_string(index=False))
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