
from pydantic import BaseModel, Field


class Employment(BaseModel):
    company_name: str | None = Field(default=None)
    job_title: str | None = Field(default=None)
    start_date: str | None = Field(default=None, description="Employment start date")
    end_date: str | None = Field(default=None,description="Employment end date")


class ResumeFields(BaseModel):
    name: str | None = Field(default=None, description="Candidate's name")
    email: str | None = Field(default=None, description="Candidate's email")
    total_experience: float | None = Field(default=None, description="Total experience in years")
    skills: list[str] = Field(default_factory=list, description="Skills, technologies and tools")
    employment_history: list[Employment] = Field(default_factory=list, description="Employment history")
