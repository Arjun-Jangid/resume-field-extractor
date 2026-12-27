# Project Notes

## Approach

I built the resume extractor using a combination of an LLM and Python-based processing.

The LLM is responsible for extracting candidate information and employment history from plain-text resumes. I used LangChain with Groq and Pydantic structured output.

Python handles total experience calculation.

The extracted fields are:

- Name
- Email
- Total years of experience
- Skills

## Important Decisions

### 1. Using structured LLM output

I chose structured output with a Pydantic schema instead of asking the model to return free-form JSON.

This makes the expected fields explicit and helps validate the response.

### 2. Calculating experience with Python

I chose to calculate total experience in Python using employment.

This gives more control over overlapping employment periods.

## Evaluation

I evaluated the system on 20 resumes with manually prepared ground-truth values.

Current results:

| Metric              |  Result |
| ------------------- | ------: |
| Name accuracy       | 100.00% |
| Email accuracy      | 100.00% |
| Experience accuracy |  80.00% |
| Skills precision    |  74.70% |
| Skills recall       |  72.51% |
| Skills F1           |  72.25% |

The evaluation uses normalized exact matching for names, emails, and skills. Experience is considered correct when the difference is within 0.1 years.

## Limitations

- Skill extraction is not fully consistent. Some relevant skills are missed, while generic phrases may be extracted as skills.
- Employment dates can be incomplete.
- Inferring an end date from the next employment start date assumes there was no gap or overlap.

## One Thing I Would Improve

I would improve skill extraction and normalization. The current evaluation shows that skills are less reliable than name and email extraction.
