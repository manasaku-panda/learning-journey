# Q1 - Given "  node.js developer  ", remove extra spaces and convert it to title case. Output must be Node.Js Developer
strs = "  node.js developer  "
print(strs.strip().title())

# Q2 - Given "ApplicationTracker", extract "Application" and "Tracker" separately.
strs = "ApplicationTracker"
str1 = strs[11:]
str2 = strs[:11]
print(str2, "....", str1)

# Q3 - Given "Node.js, Python, Angular, MySQL", convert it into a list of skills. ["Node.js","python","Angular","MySQL"]
strs = "Node.js, Python, Angular, MySQL"
print(strs.split(", "))

# Q4 - Reverse a String
strs = "Python"
print(strs[::-1])

# Q5 - Count Characters
strs = "ApplicationTracker"
print(len(strs))

# Q6 - Check Substring -- Check whether "Python" exist in "Python Developer"
strs = "Python Developer"
print ("Python" in strs)

# Q7 - Replace Text -- Replace Java with Python.
strs = "I love Java" 
print(strs.replace("Java","Python"))

# Q8 - Count Occurrences -- Count how many times "Python" appears.
strs = "Python Java Python React Python" 
print(strs.count("Python"))

# Q9 - First and Last Character
strs = "Developer"
print(strs[0], strs[-1])

# Q10 - Extract Domain
strs = "manasa@gmail.com"
print(strs.split('@')[-1])

# Q11 - Palindrome Check
strs = "madam"
if strs == strs[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
