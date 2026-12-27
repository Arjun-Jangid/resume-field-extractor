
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
        llm = ChatGroq(
            api_key=GROQ_API_KEY,
            model=ANSWER_MODEL,
            timeout=30
        )

        structured_llm = llm.with_structured_output(ResumeFields)
        chain = RESUME_EXTRACTION_PROMPT | structured_llm
        result = chain.invoke({"resume_text": resume_text})

        if result is None:
            print("LLM returned empty response")
            return None

        total_months = calculate_total_experience(
            result.employment_history
        )

        if total_months is None:
            return None

        result.total_experience = round(total_months / 12, 2)

        return result

    except ValidationError:
        print("Invalid structured response")
        return None


def get_month_index(date_str):

    if not date_str or not date_str.strip():
        return None

    date_str = date_str.strip()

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

        except ValueError:
            print(f"Invalid date format: {date_str}")
            return None

    return year * 12 + month - 1


def calculate_employment_months(start_date, end_date):

    start = get_month_index(start_date)
    end = get_month_index(end_date)

    if start is None or end is None:
        return None

    if end < start:
        raise ValueError("Invalid time interval")

    return end - start + 1


def merge_employment_periods(employment_history):

    periods = []

    for employment in employment_history:

        start = get_month_index(employment.start_date)
        if start is None:
            continue

        end = get_month_index(employment.end_date)

        periods.append((start, end))

    periods.sort(key=lambda x: x[0])

    for i in range(len(periods)):

        start, end = periods[i]

        if end is None and i < len(periods) - 1:
            end = periods[i + 1][0]

        periods[i] = (start, end)

    periods = [
        (start, end)
        for start, end in periods
        if end is not None
    ]

    if not periods:
        return []


    merged_periods = []
    current_period = periods[0]

    for period in periods[1:]:

        if period[0] <= current_period[1]:

            current_period = (
                current_period[0],
                max(current_period[1], period[1])
            )

        else:
            merged_periods.append(current_period)
            current_period = period

    merged_periods.append(current_period)

    return merged_periods


def calculate_total_experience(employment_history):

    if not employment_history:
        return 0

    merged_periods = merge_employment_periods(employment_history)

    total_months = 0

    for start, end in merged_periods:
        total_months += end - start + 1

    return total_months
