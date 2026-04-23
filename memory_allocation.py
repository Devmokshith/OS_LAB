import random
import matplotlib.pyplot as plt

n_block = int(input("NO of blocks:"))
n_files = int(input("NO of files:"))
c = int(input("1.best 2.worst 3.fist"))

block_st = [random.randint(0,1) for _ in range(n_block)]
block_sz = [random.randint(10, 60) if b == 0 else 0 for b in block_st]
file_sz = [random.randint(5,30) for _ in range(n_files)]

free_block = [(block_sz[i], i) for i in range(n_block) if block_st[i] == 0]

allocation = [-1] * n_files
fragment   = [0] * n_files
used       = [False] * n_block

method="first"

if c == 1:
    free_block.sort()
    method="best"
elif c == 2:
    method="worst"
    free_block.sort(reverse=True)

for i in range(n_files):
    for sz, idx in free_block:
        if sz >= file_sz[i] and not used[idx]:
            allocation[i] = idx
            fragment[i] = sz - file_sz[i]
            used[idx] = True
            break

print("\nFile_no  File_size  Block_no  Block_size  Fragment")
print("-"*50)
for i in range(n_files):
    if allocation[i] != -1:
        print(f"{i+1}\t{file_sz[i]}\t{'B'+str(allocation[i]+1)}\t{block_sz[allocation[i]]}\t{fragment[i]}")
    else:
        print(f"{i+1:<8}{file_sz[i]:<11}{'NA':<10}{'NA':<12}{'NA'}")



block_to_file = {}
for i, b in enumerate(allocation):
    if b != -1:
        block_to_file[b] = f"P{i+1}"

fig, ax = plt.subplots(figsize=(4, 9))
ax.set(xlim=(0, 1), ylim=(0, n_block))
ax.axis("off")

for i in range(n_block):
    y = n_block - i - 1
    ax.text(-0.05, y + 0.5, f"B{i+1}", ha="right", va="center")
    
    if block_st[i] == 1:
        color = "yellow"
        text = "USED"
    elif used[i]:
        color = "green"
        label = block_to_file.get(i, "")
        text = f"{label} {block_sz[i]} KB"
    else:
        color = "white"
        text = f"{block_sz[i]} KB"

    ax.add_patch(plt.Rectangle((0, y), 1, 1, color=color, ec="black"))
    ax.text(0.5, y + 0.5, text, ha="center", va="center")

ax.set_title(f"Memory Allocation using {method.upper()} Fit (OS View)")
plt.show()