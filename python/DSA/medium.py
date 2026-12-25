# Check whether the string is a palindrome after ignoring spaces and case.

s = "A man a plan a canal Panama"
actualstring = ''.join(s.split()).lower()
print("Palli" if actualstring == actualstring[::-1] else "Not Palli")

# Q2. Move Zeros to End - Move all zeros to the end while maintaining the relative order of non-zero elements.
arr = [0, 1, 0, 3, 12]
i = 0
numofzeros = 0
for num in arr:
    if num != 0:
        arr[i] = num
        i+= 1
    else:
        numofzeros += 1

for j in range(numofzeros):
    arr[i] = 0
    i += 1
print(arr)

# Q3. Remove Duplicates from Sorted Array - Remove duplicates in-place.
arr = [1, 1, 2, 2, 3, 4, 4, 5]

i = 1
j = 0

while i < len(arr):
    if arr[i] != arr[j]:
        j += 1
        arr[j] = arr[i]

    i += 1

print(arr[:j+1])

# Q4. Reverse Array - Reverse the array in-place using the two-pointer approach.
arr = [-5, 10, 0, 25, 30, 45, 60]
i,j = 0, len(arr) - 1
while i < j:
    temp = arr[j]
    arr[j] = arr[i]
    arr[i] = temp
    i += 1
    j -= 1

print(arr)

# Find the element that appears most frequently. If multiple elements have the same maximum frequency, handle the tie consistently.

nums = [4, 5, 4, 2, 5, 4, 5, 3, 2]
dicts = {}
for num in nums:
    dicts[num] = dicts.get(num,0)+1
max_count = max(dicts.values())
top_element = [elem for elem,count in dicts.items() if count == max_count]
print(top_element)
