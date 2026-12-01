from dummy_data.jobs import jobs

#Check whether a candidate meets a minimum experience requirement.
candiate_exp = int(input("Enter Years Of expreince:"))

result_jobs = [job for job in jobs if job['min_exp'] <= candiate_exp]

if len(result_jobs) == 0:
    print("No Job Available!!")

for job in result_jobs:
    print(f"{job['job_title']} At Company:- {job['company']}")

# Categorize jobs into low, medium and high salary.

for job in jobs:
    decord_jo = [amount.replace('₹', '').replace(',', '').strip()
                 for amount in job['salary'].split(' - ')]
    minsal, maxsal = int(decord_jo[0]), int(decord_jo[1])
    if minsal <= 1800000:
        print(f"{job['company']} - paying less than average")


# A candidate must have at least 2 years of experience, expected salary below the job salary, and Python in their skills.
expected_sal = 2100000
for job in jobs:
    decord_jo = [amount.replace('₹', '').replace(',', '').strip()
                     for amount in job['salary'].split(' - ')]
    minsal, maxsal = int(decord_jo[0]), int(decord_jo[1])

    if job['min_exp'] <= 4 and minsal <= expected_sal <= maxsal and "Python" in job['skills']:
        print(f"{job['company']} is offering and it's salary: {job['salary']} skills required: {job['skills']}")