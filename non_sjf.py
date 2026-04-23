import random
import pandas as pd
import matplotlib.pyplot as plt

n = int(input("Enter number of process:"))
process = []

for i in range(n):
    process.append({
        'pid':f"p{i+1}",
        'at': random.randint(0,10),
        'bt': random.randint(1, 10),
        'cm': False
    })

cmpc = 0
ct = 0
tl = []

while cmpc < n:
    avail = [p for p in process if not p['cm'] and p['at'] <= ct]
    
    if not avail:
        nxj = min(p['at'] for p in process if not p['cm'])
        tl.append(('Idle', ct, nxj))
        ct = nxj
    else:
        shj = min(avail, key=lambda x : (x['bt'], x['at']))

        shj['ct'] = ct + shj['bt']
        shj['tat'] = shj['ct'] - shj['at']
        shj['wt'] = shj['tat'] - shj['bt']

        tl.append((shj['pid'], ct,shj['ct']))
        shj['cm'] = True
        cmpc += 1
        ct = shj['ct']


df = pd.DataFrame(process)
print("cpu scheduling non SJF")
print(df.to_string(index=False))
print(f"average tat: {df['tat'].mean()}")
print(f"average wt:  {df['wt'].mean()}")

fig, ax = plt.subplots(figsize=(10, 5))
up = df['pid'].unique()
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