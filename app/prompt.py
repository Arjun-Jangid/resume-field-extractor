
from langchain_core.prompts import PromptTemplate


RESUME_EXTRACTION_PROMPT = PromptTemplate(
    template="""
You are a resume information extraction assistant.

Your task is to accurately extract structured information
from the candidate's resume.

FIELDS TO EXTRACT:

1. name: Candidate's full name.
2. email: Candidate's email address.
3. skills: List of technical and professional skills explicitly mentioned in the resume.
4. employment_history: A list of ALL identifiable employment records.

EMPLOYMENT EXTRACTION RULES:

- Carefully examine the entire WORK EXPERIENCE, EXPERIENCE, PROFESSIONAL EXPERIENCE, and EMPLOYMENT HISTORY sections.
- Extract EVERY employment record mentioned in these sections.
- Do not stop after extracting the first or second record.
- Include current, previous, and ongoing employment.
- Include paid employment regardless of whether it is full-time, contract, remote, or on-site.
- Do not exclude an employment record just because its employment type is not explicitly mentioned.
- Also calculate internships and volunteer work.
- Extract company name, job title, start date, and end date.
- Format dates as YYYY-MM.
- If an employment period is ongoing, set end_date to "Present".
- Recognize "Present", "Currently Working", "Till Date", and "Current" as indicators of ongoing employment.
- Never skip an ongoing employment record.
- If an employment entry contains only one date and no date range,
- Treat that date as the start_date and set end_date to null.
- Extract employment records in chronological order, from oldest to newest.
- Do not assume an end date or invent one.
- Do not invent or assume missing dates.
- If a date is unavailable, return null for that date.
- If no employment records are found, return an empty list.

GENERAL EXTRACTION RULES:

- Extract only information supported by the resume.
- Never hallucinate or invent information.
- Return null if name or email is missing.
- Return an empty list if no skills are found.
- Do not calculate total experience.
- Python will calculate total employment experience separately.
- Do not count internships as employment experience.

RESUME:

{resume_text}
""",
    input_variables=["resume_text"],
)
