str = "Test_String"
print(str[2:8]) 

# str[ : 4 ] is same as str[ 0 : 4]
# str[ 1 : ] is same as str[ 1 : len(str) ]

# slicing Negative Index
str = "apple"
print(str[-3:-1])

strs = "how can someone be this careless"
print(strs.endswith("se")) #returns true if string ends with substr
print(strs.capitalize()) #capitalizes 1st char
print(strs.startswith("how"))
str1 = strs.replace("how", "when") #replaces all occurrences of how with when but does modify in place
print(strs, str1)

print(strs.find("e")) #returns 1st index of 1st occurrence if notfound then -1
print(strs.count("e")) #counts the occurrence of substr in string if not found then 0

# WAP to input user’s first name & print its length
strss = "mpanda"
print("len of mpanda",len(strss))

# WAP to find the occurrence of ‘$’ in a String
stringss = "thisss $ or this how $"
print(stringss.count('$'))

strs = "THIS IS A STRING"

strrev = strs[::-1]
print(strrev)