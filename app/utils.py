
from datetime import datetime, date
from pydantic import ValidationError
from langchain_groq import ChatGroq

from app.schema import ResumeFields
from app.prompt import RESUME_EXTRACTION_PROMPT
from config import ANSWER_MODEL, GROQ_API_KEY



def extract_resume_fields(resume_text):

    if not resume_text or not resume_text.strip():
        print("Resume text is empty")
        return None

    try:
        llm = ChatGroq(api_key=GROQ_API_KEY, model=ANSWER_MODEL, timeout=30)

        structured_llm = llm.with_structured_output(ResumeFields)
        chain = RESUME_EXTRACTION_PROMPT | structured_llm
        result = chain.invoke({"resume_text": resume_text})

        if result is None:
            print("LLM returned empty response")
            return None

        return result
    
    except ValidationError as e:
        print("Invalid structured response")
        return None



def get_month_index(date_str):
    date_str = date_str.strip()

    if not date_str:
        print("Employment date is missing")
        return None
    
    ongoing_values = {"present", "on-going", "ongoing", "current"}

    if date_str.lower() in ongoing_values:
        current_date = date.today()
        year = current_date.year
        month = current_date.month

    else:
        try:
            parsed_date = datetime.strptime(date_str, "%Y-%m")
            year = parsed_date.year
            month = parsed_date.month

        except ValueError as e:
            print(f"Invalid date format: {date_str}")
            return None

    return year * 12 + month - 1



def calculate_employment_months(start_date, end_date):

    start = get_month_index(start_date)
    end = get_month_index(end_date)

    if start is None or end is None:
        return None

    if end < start:
        raise ValueError(f"Invalid time interval")

    return end - start + 1



def calculate_total_experience(employment_history):

    if not employment_history:
        return 0

    total_months = 0

    for employment in employment_history:

        if not employment.start_date or not employment.end_date:
            raise ValueError(f"Missing dates {employment.company_name}.")

        months = calculate_employment_months(
            employment.start_date,
            employment.end_date
        )

        if months is None:
            return None

        total_months += months

    return total_months
