# Q1 - Reverse Array In-Place
arr = [1, 2, 3, 4, 5]
print(arr[::-1],"Arr Reverse...")

# Q2. Two Sum – Sorted Array
arr = [1, 2, 4, 6, 8, 9]
target = 10

i, j = 0, len(arr) - 1

while i < j:
    total = arr[i] + arr[j]

    if total == target:
        print(i, j)
        break
    elif total < target:
        i += 1
    else:
        j -= 1

# Q3. Check Palindrome Array
arr = [1, 2, 3, 2, 1]
ispalindrome = 1
i,j = 0, len(arr) - 1
while i < j:
    if arr[i] == arr[j]:
        i += 1
        j -= 1
        continue
    else:
        ispalindrome = 0
        break

if ispalindrome == 1:
    print("Palindrome")
else:
    print("Not Palindrome")