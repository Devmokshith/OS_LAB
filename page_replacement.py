import random
import matplotlib.pyplot as plt

def simulate(pages, capacity, algo):
    frames = []
    history = []
    status = []
    changes = []
    faults = 0
    pointer = 0         
    last_used = {}

    for i, page in enumerate(pages):

        if page in frames:
            status.append("HIT")
            changes.append("-")
        else:
            faults += 1
            status.append("FAULT")

            if len(frames) < capacity:
                frames.append(page)
                changes.append(f"->{page}")
            else:
                if algo == "FIFO":
                    idx = pointer
                    pointer = (pointer + 1) % capacity

                elif algo == "LRU":
                    lru_page = min(frames, key=lambda x: last_used.get(x, -1))
                    idx = frames.index(lru_page)

                elif algo == "OPTIMAL":
                    future = pages[i+1:]
                    idx = max(range(len(frames)), key=lambda j: future.index(frames[j]) if frames[j] in future else float('inf'))

                changes.append(f"{frames[idx]}->{page}")
                frames[idx] = page

        last_used[page] = i
        history.append(frames[:])

    return faults, history, status, changes
    
try:
    n = int(input("Ref string size: "))
    capacity = int(input("Frame slots: "))
    choice = int(input("1.FIFO  2.LRU  3.OPTIMAL\nChoice: "))
    algo = ["FIFO", "LRU", "OPTIMAL"][choice - 1]
except:
    exit("Invalid Input")

pages = [random.randint(1, 9) for _ in range(n)]

faults, history, status, changes = simulate(pages, capacity, algo)

print(f"\nAlgorithm: {algo}")
print(f"Frames: {capacity}")
print(f"Total Pages: {n}")
print(f"Hits: {n - faults}")
print(f"Faults: {faults}")
print("Ref String:", pages)

table = []
for i in range(capacity):      
    row = []
    for h in history:              
        if i < len(h):
            row.append(h[i])       
        else:
            row.append("")       
    table.append(row)
    
table += [status, changes]

rows = [f"Frame {i+1}" for i in range(capacity)] + ["Status", "Change"]

plt.figure(figsize=(10, 5))
plt.axis('off')

plt.table(cellText=table, rowLabels=rows, colLabels=list(map(str, pages)), loc='center', cellLoc='center')

plt.show()