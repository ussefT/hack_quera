# مسابقه2  شکلات سازی 

from collections import defaultdict
import heapq

# split input 
n, k = map(int, input().split())

# get second input amount first input
a = [int(input()) for _ in range(n)]

# runs
runs = []
i = 0
while i < n:
    j = i
    while j < n and a[j] == a[i]:
        j += 1
    runs.append((a[i], j - i))  
    i = j

m = len(runs)

left = 0
distinct = 0

cnt_runs = defaultdict(int)     
weight = defaultdict(int)        

heap = []

ans = 0

for right in range(m):
    flavor, length = runs[right]

    if cnt_runs[flavor] == 0:
        distinct += 1

    cnt_runs[flavor] += 1
    weight[flavor] += length

    heapq.heappush(heap, (-weight[flavor], flavor))

    while distinct > k + 1:
        f, l = runs[left]

        cnt_runs[f] -= 1
        weight[f] -= l

        heapq.heappush(heap, (-weight[f], f))

        if cnt_runs[f] == 0:
            distinct -= 1

        left += 1

    while heap:
        neg_w, f = heap[0]
        if -neg_w == weight[f]:
            ans = max(ans, -neg_w)
            break
        heapq.heappop(heap)

print(ans)