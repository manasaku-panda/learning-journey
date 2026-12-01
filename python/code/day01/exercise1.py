from dummy_data.jobs import jobs

# Print only jobs with status Applied.
applied_jobs = [job for job in jobs if job["status"] == "Applied"]
for job in applied_jobs:
    print(f"{job['job_title']} at {job['company']} | {job['salary']}")

# Print jobs requiring 3 years or less experience.
exprienc_jobs = [job for job in jobs if job['experience_required'].split()[0] == '3-5']
for exp in exprienc_jobs:
    print(exp['job_title'])

# Print jobs containing Pytest as a skill

Pytest_jobs = [job for job in jobs if 'Pytest' in job['skills']]
for job in Pytest_jobs:
    print(f"{job['job_title']} | Skills: {job['skills']}")