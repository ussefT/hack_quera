t = int(input())
results = []

for _ in range(t):
    nums = list(map(int, input().split()))
    if sum(nums[:3]) == sum(nums[3:]):
        results.append("Possible")
    else:
        results.append("Impossible")

for r in results:
    print(r)

        