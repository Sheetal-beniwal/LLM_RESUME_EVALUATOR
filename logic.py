import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import json

from models import JD, Resume, Evaluation

load_dotenv()
api_key = os.getenv("GROQ_API_KEY") 
if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=api_key)  
model = "llama-3.3-70b-versatile"

def ask_llm(system_prompt, user_prompt):
    response_format={
        "type": "json_object"
    }
    message_system ={
        "role":"system",
        "content":system_prompt
    }
    message = {
        "role":"user",
        "content":user_prompt
    }

    messages = [message_system,message]
    response = client.chat.completions.create(model=model,messages=messages,response_format=response_format)

    answer=response.choices[0].message.content
    
    return answer


def extract_resume(text):
    
    schema = Resume.model_json_schema()

    system_prompt = f"""
    You are an expert resume parser.

    Extract the candidate's information from the resume.

    Return ONLY valid JSON.

    Follow this schema:

    {schema}
    """

    prompt = f"""
      Resume:

      {text}
      """


    answer=ask_llm(system_prompt, prompt)
    data = json.loads(answer)
    resume = Resume(**data)
    return resume


def extract_jd(text):
    schema = JD.model_json_schema()

    system_prompt=f"""
    Extract the job description information from the job description text and classify the role, required skills, preferred skills, education, experience, location and salary range.
    The output should be a JSON object based on this schema: {schema}   
"""
    prompt=f"""
    You are a job description evaluator. A company has sent the following job description: "{text}".
    Please extract the job description information from it and classify what category the role, required skills,    preferred skills, education, experience, location and salary range is        
"""
    
    answer=ask_llm(system_prompt, prompt)
    data = json.loads(answer)
    jd = JD(**data)
    return jd


def evaluate(resume, jd):
    schema = Evaluation.model_json_schema()

    system_prompt = f"""
You are an expert ATS Resume Evaluator.

Compare the candidate's resume with the job description.

Do semantic matching instead of exact keyword matching.

Examples:
- React.js = React
- MongoDB = Database
- Express.js = Backend Framework

Give an ATS score between 0 and 100.

While scoring, consider:

- Skill Match (40%)
- Experience (25%)
- Education (10%)
- Projects (15%)
- Resume Quality (10%)

Return ONLY valid JSON according to this schema:

{schema}
"""
    user_prompt=f"""
    Resume: {resume},
    Job Description : {jd}"""

    answer = ask_llm(system_prompt,user_prompt)
    data = json.loads(answer)
    evaluation = Evaluation(**data)
    return evaluation



    


