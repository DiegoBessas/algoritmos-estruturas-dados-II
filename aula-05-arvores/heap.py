import heapq

heap = []
valores = [5, 3, 8, 1, 2]

for v in valores:
    heapq.heappush(heap, v)

print("Heap:", heap)

while heap:
    print(heapq.heappop(heap), end=" ")
