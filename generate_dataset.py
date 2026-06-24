"""
This creates india_ai_ml_jobs.csv which the dashboard reads from.
"""

import pandas as pd
import random

random.seed(42)

# --- Real-world inspired data ---
companies = {
    "Bangalore": [
        "Flipkart", "Swiggy", "Zomato", "Razorpay", "Meesho", "CRED", "Unacademy",
        "PhonePe", "Freshworks", "Ola", "Byju's", "InMobi", "Mu Sigma", "Sigmoid",
        "Fractal Analytics", "Tiger Analytics", "Quantiphi", "Analyttica", "Cloudleaf",
        "Navi Technologies", "Darwinbox", "LeadSquared", "Clevertap", "MoEngage",
        "Netmeds", "Bounce", "Rapido", "Urban Company", "Dunzo", "slice"
    ],
    "Kolkata": [
        "ITC Infotech", "Wipro Kolkata", "TCS Kolkata", "Infosys Kolkata",
        "Cognizant Kolkata", "Capgemini Kolkata", "HCL Kolkata",
        "Technocraft", "Webel", "Bengal Shrachi", "Mindtree Kolkata",
        "Accenture Kolkata", "IBM Kolkata", "Mphasis", "NIIT Technologies"
    ]
}

roles = [
    "Machine Learning Engineer", "Data Scientist", "AI Engineer",
    "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer",
    "Data Analyst", "Deep Learning Engineer", "Research Scientist",
    "AI Product Manager", "ML Platform Engineer", "LLM Engineer"
]

skills_pool = {
    "Machine Learning Engineer":   ["Python", "Scikit-learn", "TensorFlow", "PyTorch", "MLflow", "SQL", "Docker"],
    "Data Scientist":              ["Python", "R", "SQL", "Pandas", "Statistics", "Tableau", "Power BI"],
    "AI Engineer":                 ["Python", "PyTorch", "TensorFlow", "FastAPI", "Docker", "Kubernetes", "AWS"],
    "NLP Engineer":                ["Python", "Hugging Face", "spaCy", "BERT", "LLMs", "FastAPI", "PyTorch"],
    "Computer Vision Engineer":    ["Python", "OpenCV", "PyTorch", "YOLO", "TensorFlow", "CUDA", "C++"],
    "MLOps Engineer":              ["Python", "Docker", "Kubernetes", "MLflow", "Airflow", "AWS", "GCP"],
    "Data Analyst":                ["SQL", "Python", "Excel", "Tableau", "Power BI", "Pandas", "Statistics"],
    "Deep Learning Engineer":      ["Python", "PyTorch", "TensorFlow", "CUDA", "Keras", "CNNs", "Transformers"],
    "Research Scientist":          ["Python", "PyTorch", "Research", "Mathematics", "Statistics", "LaTeX", "Arxiv"],
    "AI Product Manager":          ["Product Strategy", "SQL", "Python", "ML Concepts", "Roadmapping", "Analytics"],
    "ML Platform Engineer":        ["Python", "Spark", "Kafka", "Docker", "Kubernetes", "Databricks", "Scala"],
    "LLM Engineer":                ["Python", "LangChain", "OpenAI API", "Hugging Face", "RAG", "Prompt Engineering", "FastAPI"]
}

experience_ranges = {
    "Entry Level (0-2 yrs)": (0, 2),
    "Mid Level (2-5 yrs)":   (2, 5),
    "Senior (5-8 yrs)":      (5, 8),
    "Lead (8+ yrs)":         (8, 12)
}

salary_ranges = {  # in LPA
    "Entry Level (0-2 yrs)": (6, 18),
    "Mid Level (2-5 yrs)":   (15, 35),
    "Senior (5-8 yrs)":      (30, 60),
    "Lead (8+ yrs)":         (50, 120)
}

sectors = ["Fintech", "Edtech", "Healthtech", "E-commerce", "SaaS", "Logistics", "Gaming", "Cybersecurity"]
work_modes = ["On-site", "Hybrid", "Remote"]

rows = []
for _ in range(600):
    city = random.choices(["Bangalore", "Kolkata"], weights=[75, 25])[0]
    company = random.choice(companies[city])
    role = random.choice(roles)
    exp_band = random.choices(
        list(experience_ranges.keys()),
        weights=[35, 35, 20, 10]
    )[0]
    exp_min, exp_max = experience_ranges[exp_band]
    experience = round(random.uniform(exp_min, exp_max), 1)
    sal_min, sal_max = salary_ranges[exp_band]
    salary_lpa = round(random.uniform(sal_min, sal_max), 1)
    top_skills = random.sample(skills_pool[role], k=random.randint(3, 5))
    sector = random.choice(sectors)
    work_mode = random.choices(work_modes, weights=[40, 45, 15])[0]
    month = random.randint(1, 12)
    year = random.choice([2024, 2025])

    rows.append({
        "company":      company,
        "role":         role,
        "city":         city,
        "sector":       sector,
        "experience_years": experience,
        "experience_band":  exp_band,
        "salary_lpa":   salary_lpa,
        "skills":       ", ".join(top_skills),
        "work_mode":    work_mode,
        "month":        month,
        "year":         year,
        "posted_date":  f"{year}-{month:02d}-{random.randint(1,28):02d}"
    })

df = pd.DataFrame(rows)
df.to_csv("india_ai_ml_jobs.csv", index=False)
print(f"✅ Dataset created: {len(df)} rows → india_ai_ml_jobs.csv")
print(df.head(3).to_string())