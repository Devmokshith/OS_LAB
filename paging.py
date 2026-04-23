import random
import math

page_size = int(input("Enter page size: "))
process_size = int(input("Enter process size: "))
memory_size = int(input("Enter memory size: "))

if page_size <= 0 or process_size <= 0 or memory_size <= 0:
    print("Invalid input")
    exit()

if memory_size % page_size != 0:
    print("Memory must be multiple of page size")
    exit()

num_pages = math.ceil(process_size / page_size)
num_frames = memory_size // page_size

if num_pages > num_frames:
    print("Not enough memory")
    exit()

offset_bits = int(math.log2(page_size))
page_bits = max(1, math.ceil(math.log2(num_pages)))
frame_bits = max(1, math.ceil(math.log2(num_frames)))
physical_bits = frame_bits + offset_bits

print("\nPages:", num_pages)
print("Frames:", num_frames)

frames = list(range(num_frames))
random.shuffle(frames)

page_table = {}
for i in range(num_pages):
    page_table[i] = frames[i]

print("\nPage Table:")
for p in page_table:
    print(f"Page {p} -> Frame {page_table[p]}")

print("\nAddress Mapping:\n")
for byte in range(process_size):
    page = byte // page_size
    offset = byte % page_size
    frame = page_table[page]
    physical = frame * page_size + offset

    byte_bin = format(byte, f'0{page_bits + offset_bits}b')
    page_bin = format(page, f'0{page_bits}b')
    offset_bin = format(offset, f'0{offset_bits}b')
    frame_bin = format(frame, f'0{frame_bits}b')
    physical_bin = format(physical, f'0{physical_bits}b')

    print(f"Byte {byte} ({byte_bin}) -> "
          f"(Page {page} ({page_bin}), Offset {offset} ({offset_bin})) -> "
          f"Frame {frame} ({frame_bin}) -> "
          f"Physical {physical} ({physical_bin})")