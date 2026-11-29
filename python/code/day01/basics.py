# Type Casting
a,b = 1, '2'
sum = a + int(b)
print(sum,"..", type(sum)) #<class 'int'>

'''
sum = a + b
print(sum,"..", type(sum)) # error [unsupported operand type(s) for +:]
'''
# WAP to input side of a square & print its area
'''
sq = int(input())
print("area is:",sq * sq)
'''
# difference between * and ** 
print(4 * 3)      # 12 (Multiplication)
print(4 ** 3)     # 64 (4 to the power of 3)

# Unpacking collections
nums = [1, 2]
more_nums = [*nums, 3, 4]        # [1, 2, 3, 4]

user = {"name": "Aarav"}
full_profile = {**user, "city": "Bhubaneswar"} # {'name': 'Aarav', 'city': 'Bhubaneswar'}

print(more_nums, full_profile)

# WAP to check if a number is muliple of 7 or not
num = 672
print("Yes" if num % 7 == 0 else "No")

