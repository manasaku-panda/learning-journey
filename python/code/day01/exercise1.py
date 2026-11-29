jobs = [
    {
        "job_title": "Senior Python Backend Developer",
        "company": "Zomato",
        "skills": ["Python", "Django", "PostgreSQL", "Redis", "Docker"],
        "salary": "₹18,00,000 - ₹24,00,000",
        "experience_required": "3+ years",
        "status": "Applied"
    },
    {
        "job_title": "Software Engineer - API Platform",
        "company": "Razorpay",
        "skills": ["Python", "FastAPI", "Kafka", "AWS", "Microservices"],
        "salary": "₹20,00,000 - ₹26,00,000",
        "experience_required": "3-5 years",
        "status": "Saved"
    },
    {
        "job_title": "Data Engineer",
        "company": "Swiggy",
        "skills": ["Python", "PySpark", "SQL", "Airflow", "Snowflake"],
        "salary": "₹16,50,000 - ₹21,00,000",
        "experience_required": "3+ years",
        "status": "Rejected"
    },
    {
        "job_title": "Full Stack Developer",
        "company": "CRED",
        "skills": ["Python", "Flask", "React", "TypeScript", "MongoDB"],
        "salary": "₹22,00,000 - ₹28,00,000",
        "experience_required": "4+ years",
        "status": "Applied"
    },
    {
        "job_title": "Cloud & DevOps Engineer",
        "company": "Flipkart",
        "skills": ["Python", "Kubernetes", "Terraform", "AWS", "CI/CD"],
        "salary": "₹17,00,000 - ₹23,00,000",
        "experience_required": "3-6 years",
        "status": "Saved"
    },
    {
        "job_title": "Machine Learning Engineer",
        "company": "PhonePe",
        "skills": ["Python", "PyTorch", "Scikit-learn", "MLOps", "SQL"],
        "salary": "₹21,00,000 - ₹27,00,000",
        "experience_required": "3+ years",
        "status": "Applied"
    },
    {
        "job_title": "Backend Engineer - Core Services",
        "company": "Meesho",
        "skills": ["Python", "FastAPI", "MySQL", "RabbitMQ", "Git"],
        "salary": "₹15,00,000 - ₹19,50,000",
        "experience_required": "3+ years",
        "status": "Rejected"
    },
    {
        "job_title": "Python Automation & SDET Lead",
        "company": "Zerodha",
        "skills": ["Python", "Pytest", "Selenium", "Linux", "REST APIs"],
        "salary": "₹16,00,000 - ₹20,00,000",
        "experience_required": "3-5 years",
        "status": "Saved"
    }
]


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