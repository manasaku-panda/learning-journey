'''
Exercise 1 – Employee dictionary
Create a dictionary containing:
- Employee ID
- Name
- Department
- Salary
- Skills
Acceptance criteria:
- Print employee name and department.
- Add a location.
- Update salary.
- Remove one skill from the skills list.
'''

employee = {
    'empid':'101',
    'name':'Ppanda',
    'department':'TestDev',
    'salary':'25000',
    'skills':['node','angular','dev']
}

print(employee['name'],employee['department'])
print(employee.get('name'),employee.get('department'),".......get method")
employee['salary'] = '98765'
del employee['skills'][0]
print(employee)

'''
Exercise 2 – Nested job records
Create a dictionary containing at least three jobs.
Each job must contain:
- Title
- Company
- Status
- Salary
- Skills
Acceptance criteria:
- Print all job titles.
- Print all company names.
- Find jobs with status Applied.
- Update one job's status to Interview.
'''
job = {
    '1':{
        'status':'hgfjh'
    },
    '2':{

    },
    '3':{

    }
}
job['1']['status'] = 'interview'
print(job)

'''
Exercise 3 – Job analytics
Use this input:
jobs = [
    {"id": 1, "status": "Applied", "company": "Infosys"},
    {"id": 2, "status": "Interview", "company": "Deloitte"},
    {"id": 3, "status": "Applied", "company": "Infosys"},
    {"id": 4, "status": "Rejected", "company": "EY"},
    {"id": 5, "status": "Interview", "company": "EY"},
    {"id": 6, "status": "Applied", "company": "Deloitte"}
]
Acceptance criteria:
- Count applications by status.
- Count applications by company.
- Print the company with the highest number of applications.
- Handle an empty jobs list.
'''

jobs = [
    {"id": 1, "status": "Applied", "company": "Infosys"},
    {"id": 2, "status": "Interview", "company": "Deloitte"},
    {"id": 3, "status": "Applied", "company": "Infosys"},
    {"id": 4, "status": "Rejected", "company": "EY"},
    {"id": 5, "status": "Interview", "company": "Infosys"},
    {"id": 6, "status": "Applied", "company": "Deloitte"}
]

jobdicts = {}
companydict = {}
for job in jobs:
    jobdicts[job['status']] = jobdicts.get(job['status'], 0) +1
    companydict[job['company']] = companydict.get(job['company'], 0) +1

max_count = max(companydict.values())
comapanyname = [com for com,count in companydict.items() if count == max_count]
print(jobdicts)
print(companydict)
print(comapanyname,"Company Name with the highest number of applications")
