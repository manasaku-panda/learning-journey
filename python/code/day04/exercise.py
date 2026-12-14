# Basic List Operations

job_titles = [
    "Python Developer",
    "Node.js Developer",
    "Angular Developer",
    "Full Stack Developer",
    "Backend Developer"
]

'''
Q1 -
Add two more job titles.
Print the updated list.
'''
job_titles.append("Test1")
job_titles.append("Test2")

'''
Q2 - 
Insert and Remove
Insert "Data Engineer" at index 2.
Print the list.
Remove "Angular Developer" by value.
Print the list.
Remove the last item.
Print the list.
'''

job_titles.insert(2,'Data Engineer')
print(job_titles)
job_titles.remove('Angular Developer')
print(job_titles,"removed")
job_titles.pop()
print(job_titles,"pop operation")

'''
Q3 -
List Manipulation
First five jobs
Last three jobs
Middle elements
'''

# First five jobs
first_five = job_titles[:5]

# Last three jobs
last_three = job_titles[-3:]

# Middle elements
middle_elements = job_titles[3:7]

print("First Five:", first_five)
print("Last Three:", last_three)
print("Middle Elements:", middle_elements)