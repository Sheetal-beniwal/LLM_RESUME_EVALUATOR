from pydantic import BaseModel

class JD(BaseModel):
    role: str
    job_description: str
    required_skills: list[str]
    preferred_skills: list[str]
    education: list[str]
    experience: str
    location: str
    salary_range: str


class Resume(BaseModel):
    name: str
    email: str
    phone: str
    education: list[str]
    projects: list[str]
    skills: list[str]
    experience: str


class Evaluation(BaseModel):
    name:str
    ats_score: int
    summary: str
    strengths: list[str]
    weaknesses: list[str]
    matched_skills: list[str]
    missing_skills: list[str]
    suggestions: list[str]