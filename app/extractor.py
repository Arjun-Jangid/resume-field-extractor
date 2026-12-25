from config import RESUMES_PATH
from app.utils import extract_resume_fields
from app.utils import calculate_total_experience


def fields_extractor(RESUMES_PATH):
    with open(file=f"{RESUMES_PATH}/rohit_resume.txt", mode="r") as f:
        resume_data = f.read()

    if not resume_data.strip():
        print("Resume file is empty.")
        return ""

    result = extract_resume_fields(resume_text=resume_data)
    total_experience = calculate_total_experience(result.employment_history) / 12
    result.total_experience = round(total_experience, 2)

    print("\nResult:",result)

fields_extractor(RESUMES_PATH)