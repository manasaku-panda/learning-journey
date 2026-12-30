# Find all elements that appear more than n/3 times.
nums = [1, 2, 3, 1, 2, 1, 4, 5, 2, 1]

count = {}
for num in nums:
    count[num] = count.get(num,0) + 1

result_count = len(nums) // 3
results = [elem for elem, c in count.items() if c > result_count]
print(results)