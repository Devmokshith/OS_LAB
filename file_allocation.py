import random

n = int(input("Enter Number of Locations:"))

disk = [False]*n

for i in range(n):
    if random.random() < 0.4:
        disk[i] = True
print(["1" if i else "0" for i in disk])


print("1. seq")
print("2. link")
print("3. inde")

c = int(input("enter option: "))

num = int(input("enter number of files: "))

for i in range(1, num+1):
    s = random.randint(1, 5)
    print(f"f size: {s}")

    if c == 1:
        acc = False
        for i in range(n-s+1):
            if not any(disk[i: i+s]):
                for j in range(i, i+s):
                    disk[j] = True

                print("Allocated blocks:", list(range(i, i+s)))
                acc = True
                break
        if not acc:
            print("no space left")

    elif c == 2:
        free = [i for i in range(n) if not disk[i]]

        if len(free) < s:
            print("no space left")
        else:
            accblock = random.sample(free, s)
            for i in accblock:
                disk[i] = True

            print("Allocated blocks (linked):")
            print(" -> ".join(map(str, accblock)))

    elif c == 3:
        free = [i for i in range(n) if not disk[i]]

        if len(free) < s+1:
            print("no space left")
        else:
            index = free[0]
            accblock = random.sample(free[1:], s)

            disk[index] = True

            for i in accblock:
                disk[i] = True

            print("indexblock: ",index)
            print("datablocks: ",accblock)

    else:
        print("invalid")
        break
    
    print(["1" if i else "0" for i in disk])
