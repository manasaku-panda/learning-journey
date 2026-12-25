'''
Exercise 1 – Remove duplicates
- Remove duplicates.
- Return unique skills.
- Convert the result back into a list.

'''
skills = ["Python", "AWS", "Python", "SQL", "AWS", "Docker"]
print(list(set(skills)))

'''
Exercise 2 – Common skills
- Find common skills.
- Find skills exclusive to job 1.
- Find skills exclusive to job 2.
Hint: Use intersection and difference.
'''

job_1 = {"Python", "AWS", "Docker", "SQL"}
job_2 = {"Python", "Node.js", "AWS", "MongoDB"}

print(job_1 & job_2,"common") #common jobs
print(job_1 - job_2) #exclusive to job 1.
print(job_2 - job_1) #skills exclusive to job 2

'''
Exercise 3 – Candidate skill matching
- Identify matched skills.
- Identify missing skills.
- Calculate the percentage of required skills matched.
Hint: Matched skills / total required skills × 100
'''

candidate = {"Python", "SQL", "AWS"}
required = {"Python", "AWS", "Docker", "SQL", "Redis"}

matchSkills = candidate & required
missingSkills = required - candidate
print(matchSkills) #matched skills
print(missingSkills) #missing skills
print((len(matchSkills) / len(required)) * 100)