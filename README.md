# Resume Field Extractor

A Python-based resume information extraction tool that reads plain-text resumes and extracts structured candidate information into JSON.

## Features

- Extracts candidate name and email.
- Extracts total years of professional experience.
- Extracts skills.
- Extracts employment history, including company, job title, and dates.
- Calculates total experience using Python date-processing logic.
- Evaluates predictions against manually prepared ground-truth data.

## Tech Stack

- Python
- LangChain
- Groq API
- Pydantic
- JSON

## Project Structure

```text
resume-field-extractor/
├── app/
│   ├── extractor.py
│   ├── utils.py
│   ├── schema.py
│   └── prompt.py
├── data/
│   └── resumes/
├── evaluation/
│   ├── ground_truth.json
│   ├── predictions.json
│   └── evaluate.py
├── tests/
├── config.py
├── requirements.txt
├── README.md
└── NOTES.md
```

## Setup

1. Clone the repository:

```bash
git clone <your-repository-url>
cd resume-field-extractor
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

macOS/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

## Running the Extractor

The extractor accepts resume text and returns structured information.

Run the extractor:

```bash
python -m evaluation.extractor
```

## Evaluation

The evaluation dataset contains 20 resumes with manually prepared ground-truth values.

The evaluation compares:

- **Name:** Exact match after normalization.
- **Email:** Exact match after normalization.
- **Experience:** Match within an difference of 0.1 years.
- **Skills:** Precision, recall, and F1 score using normalized exact matching.

Run the evaluation:

```bash
python -m evaluation.evaluate
```
