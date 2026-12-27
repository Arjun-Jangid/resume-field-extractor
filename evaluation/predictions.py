import json
from app.utils import extract_resume_fields
from config import  RESUMES_PATH


all_results = {}

for i in range(1, 21):

    try:
        with open(f"{RESUMES_PATH}/resume_{i}.txt", "r") as f:
            resume_data = f.read()

        result = extract_resume_fields(resume_text=resume_data)

        if result is None:
            print(f"Resume {i}: Extraction failed")
            continue

        all_results[f"resume_{i}"] = result.model_dump()

        print(f"Resume {i}: Extraction successful")

    except Exception as e:
        print(f"Resume {i}: {e}")



with open("evaluation/predictions.json", "w") as f:
    json.dump(all_results, f, indent=4)


print("\nAll predictions saved successfully!")